#!/usr/bin/env python3
"""Build a private, page-grounded corpus from a local PDF or text source. No network access.
Outputs are unverified working material; source files and OCR outputs must not be published."""
import argparse, hashlib, json, os, pathlib, re, subprocess, tempfile
import fitz
os.environ.setdefault("OMP_THREAD_LIMIT","1")
def sha(data): return hashlib.sha256(data).hexdigest()
def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
    tmp.replace(path)
def scan(source,output,metadata,perform_ocr=False):
    raw=source.read_bytes()
    result={"source":metadata,"sha256":sha(raw),"bytes":len(raw),"rights":"unreviewed","academic_status":"unreviewed","pages":[]}
    if metadata.get("bytes") and len(raw)!=metadata["bytes"]: raise ValueError("Source size mismatch")
    if source.suffix.lower()!=".pdf":
        result["text"]=raw.decode("utf-8-sig",errors="replace")
        result["status"]="text_extracted";write(output,result);return result
    with fitz.open(source) as doc:
        for n,p in enumerate(doc,1):
            text=p.get_text("text",sort=True);words=p.get_text("words",sort=True)
            images=[{"bbox":x["bbox"],"width":x["width"],"height":x["height"]} for x in p.get_image_info()]
            pix=p.get_pixmap(matrix=fitz.Matrix(.75,.75),colorspace=fitz.csGRAY,alpha=False)
            native_chars=len(re.sub(r"\s","",text))
            image_fraction=max(((fitz.Rect(x["bbox"])&p.rect).get_area()/max(p.rect.get_area(),1) for x in images),default=0)
            need=native_chars<70 or image_fraction>=.025
            page={"page":n,"size":[p.rect.width,p.rect.height],"rotation":p.rotation,"native_text":text,"native_words":words,
                  "native_chars":native_chars,"images":images,"render_sha256":sha(pix.samples),"ocr_status":"pending" if need else "not_required",
                  "visual_review":"pending","lesson_mapping":"unreviewed","answer_verification":"unreviewed"}
            if need and perform_ocr:
                # Full-page OCR preserves text that occurs inside raster images; separate from native text.
                try:
                    pix=p.get_pixmap(dpi=160,colorspace=fitz.csGRAY,alpha=False)
                    with tempfile.TemporaryDirectory() as tmp:
                        inp=pathlib.Path(tmp)/"page.png";pix.save(inp);out=pathlib.Path(tmp)/"ocr"
                        subprocess.run(["tesseract",str(inp),str(out),"-l","eng","--dpi","160","--psm","3","txt","tsv"],check=True,timeout=60,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
                        page["ocr_text"]=out.with_suffix(".txt").read_text(encoding="utf8",errors="replace")
                        page["ocr_tsv"]=out.with_suffix(".tsv").read_text(encoding="utf8",errors="replace")
                        page["ocr_status"]="extracted"
                except Exception as e: page["ocr_status"]="failed";page["ocr_error"]=str(e)
            result["pages"].append(page)
        result["page_count"]=len(doc)
    result["status"]="page_indexed";write(output,result);return result
def public_summary(result):
    return {"sha256":result["sha256"],"bytes":result["bytes"],"status":result["status"],"page_count":result.get("page_count"),
        "pages":[{"page":p["page"],"native_chars":p["native_chars"],"image_count":len(p["images"]),"render_sha256":p["render_sha256"],"ocr_status":p["ocr_status"],"visual_review":"pending"} for p in result["pages"]]}
def main():
    a=argparse.ArgumentParser()
    a.add_argument("source",type=pathlib.Path);a.add_argument("output",type=pathlib.Path);a.add_argument("--metadata",required=True);a.add_argument("--ocr",action="store_true");a.add_argument("--searchable-pdf",type=pathlib.Path)
    o=a.parse_args(); metadata=json.loads(o.metadata);result=scan(o.source,o.output,metadata,o.ocr)
    if o.searchable_pdf and o.source.suffix.lower()==".pdf":
        # OCRmyPDF preserves original visually rendered content. Native-text pages are left intact.
        o.searchable_pdf.parent.mkdir(parents=True,exist_ok=True)
        subprocess.run(["ocrmypdf","--skip-text","--output-type","pdf","--jobs","1","--language","eng",str(o.source),str(o.searchable_pdf)],check=True)
        with fitz.open(o.searchable_pdf) as f:
            if len(f)!=result["page_count"]: raise ValueError("Searchable PDF page count mismatch")
    print(json.dumps(public_summary(result),separators=(",",":")))
if __name__=="__main__":main()
