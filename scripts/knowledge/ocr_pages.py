#!/usr/bin/env python3
"""Resume per-page OCR from native scan records. Store all content privately."""
import concurrent.futures as cf, csv, io, json, os, pathlib, subprocess, sys, tempfile
import fitz
os.environ["OMP_THREAD_LIMIT"]="1"
def write(path,value):
 path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_suffix(".tmp");tmp.write_text(json.dumps(value,ensure_ascii=False),encoding="utf8");tmp.replace(path)
def worker(t):
 root,key,number,docmeta=t; root=pathlib.Path(root);dest=root/"ocr"/key/(str(number)+".json")
 if dest.exists():return key,number,"cached"
 try:
  with fitz.open(root/"source"/(key+".pdf")) as doc:
   p=doc[number-1]; area=max(1,p.rect.get_area()); im=[fitz.Rect(x["bbox"])&p.rect for x in docmeta["images"]]
   if docmeta["native_chars"]<70 or p.rotation or max((r.get_area()/area for r in im),default=0)>.45: clips=[p.rect]
   else: clips=[r for r in im if r.get_area()/area>=.025]
   regions=[]
   for clip in clips:
    scale=min(160/72,2600/max(clip.width,clip.height,1));pix=p.get_pixmap(matrix=fitz.Matrix(scale,scale),clip=clip,colorspace=fitz.csGRAY,alpha=False)
    with tempfile.TemporaryDirectory() as td:
     inp=pathlib.Path(td)/"i.png";pix.save(inp);out=pathlib.Path(td)/"ocr"
     subprocess.run(["tesseract",str(inp),str(out),"-l","eng","--psm","3","txt","tsv"],check=True,timeout=45,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
     tsv=out.with_suffix(".tsv").read_text(encoding="utf8",errors="replace"); text=out.with_suffix(".txt").read_text(encoding="utf8",errors="replace")
     words=[]
     for row in csv.DictReader(io.StringIO(tsv),delimiter="\t"):
      if row.get("level")!="5" or not row.get("text","").strip():continue
      x,y,w,h=[int(row[k]) for k in ("left","top","width","height")]
      words.append({"bbox":[(pix.x+x)/scale,(pix.y+y)/scale,(pix.x+x+w)/scale,(pix.y+y+h)/scale],"text":row["text"],"confidence":float(row["conf"])})
     regions.append({"clip":list(clip),"text":text,"words":words})
  result={"source_key":key,"page":number,"status":"ocr_extracted","regions":regions,"academic_review":"pending","visual_review":"pending"}
 except Exception as e:result={"source_key":key,"page":number,"status":"ocr_failed","error":str(e)}
 write(dest,result);return key,number,result["status"]
def main():
 root=pathlib.Path(sys.argv[1]).resolve();jobs=[]
 for file in sorted((root/"extracted").glob("*.json")):
  d=json.loads(file.read_text());key=d["source"]["key"]
  for p in d["pages"]:
   if p["ocr_status"]=="pending" and not (root/"ocr"/key/(str(p["page"])+".json")).exists():
    jobs.append((str(root),key,p["page"],{x:p[x] for x in ("images","native_chars")}))
 # Prioritize actual image-only scans; native-image crops are next. Deterministic, restartable.
 jobs.sort(key=lambda t:(t[3]["native_chars"]>=70,t[1],t[2]))
 print("Queued",len(jobs),flush=True); n=0;counts={}
 with cf.ProcessPoolExecutor(max_workers=int(sys.argv[2]) if len(sys.argv)>2 else 7) as pool:
  fs=[pool.submit(worker,t) for t in jobs]
  for f in cf.as_completed(fs):
   key,page,status=f.result();counts[status]=counts.get(status,0)+1;n+=1
   if n%20==0 or n==len(jobs):print(n,len(jobs),counts,flush=True)
if __name__=="__main__":main()
