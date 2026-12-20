#!/usr/bin/env python3
"""Propose page-level curriculum references; never certify mappings or answer keys."""
import json, pathlib, re, sys
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
GUIDES={"Accounting":["ACC-036"],"Business_Studies":["BS-039","BS-040"],"ICT":["ICT-064","ICT-065"]}
# Use explicit competency level headings, excluding main .0 headings.
PATTERN=re.compile(r"(?im)^\s*Competency\s+level\s+(\d+\.\d+)\s*[-.:]*\s*(?=\S)")
def extract_segments(d):
    marks=[]
    for p in d["pages"]:
        found=PATTERN.findall(p["native_text"])
        if len(found)==1 and not found[0].endswith(".0"):marks.append((p["page"],found[0]))
    # repeated heading references for same competency are not distinct segment starts.
    uniq=[]
    for p,c in marks:
        if not uniq or uniq[-1][1]!=c:uniq.append((p,c))
    for i,(p,c) in enumerate(uniq):
        end=(uniq[i+1][0]-1) if i+1<len(uniq) else len(d["pages"])
        text="\n".join(x["native_text"] for x in d["pages"][p-1:end])
        if len(text.strip())>150:
            yield {"guide_key":d["source"]["key"],"competency":c,"guide_pages":[p,end],"text":text}
def main(root,out):
    root=pathlib.Path(root);out=pathlib.Path(out);out.mkdir(parents=True,exist_ok=True)
    docs=[json.loads(p.read_text()) for p in sorted((root/"extracted").glob("*.json"))]
    for s,guide_keys in GUIDES.items():
        subset=[d for d in docs if d["source"]["subject"]==s];segments=[m for d in subset if d["source"]["key"] in guide_keys for m in extract_segments(d)]
        if not segments:raise ValueError("No teacher guide segments: "+s)
        vector=TfidfVectorizer(stop_words="english",ngram_range=(1,2),max_features=40000,sublinear_tf=True)
        refs=vector.fit_transform([x["text"] for x in segments])
        rows=[];pages_total=0;candidate_count=0
        for d in subset:
            k=d["source"]["key"]; candidates=[]
            for p in d["pages"]:
                pages_total+=1
                if k in guide_keys:
                    matches=[{"competency":g["competency"],"guide_key":k,"guide_pages":g["guide_pages"],"method":"explicit_heading_range"} for g in segments if g["guide_key"]==k and g["guide_pages"][0]<=p["page"]<=g["guide_pages"][1]]
                    candidates.append({"page":p["page"],"status":"heading_range_candidate" if matches else "unmapped","candidates":matches});candidate_count+=bool(matches);continue
                t=p["native_text"];ocr=root/"ocr"/k/(str(p["page"])+".json")
                if ocr.exists():
                    rec=json.loads(ocr.read_text());t+="\n"+"\n".join(r.get("text","") for r in rec.get("regions",[]))
                if len(t.strip())<100:
                    candidates.append({"page":p["page"],"status":"insufficient_text","candidates":[]});continue
                score=cosine_similarity(vector.transform([t]),refs)[0];idx=np.argsort(-score)[:3]
                # Never force a weak match or claim it is a verified mapping.
                matches=[{**{n:segments[j][n] for n in ("competency","guide_key","guide_pages")},"similarity":round(float(score[j]),4),"method":"tfidf_guide_similarity"} for j in idx if score[j]>=.09]
                candidates.append({"page":p["page"],"status":"candidate_review_required" if matches else "unmapped","candidates":matches});candidate_count+=bool(matches)
            rows.append({"source_key":k,"pages":candidates})
        obj={"schema_version":1,"subject":s,"status":"unverified_page_candidates","guide_coverage":"grade 13 only; grade 12 official guide missing" if s=="Accounting" else "grades 12 and 13","method":"Explicit teacher-guide heading segmentation, TF-IDF cosine similarity; no question-level mappings or answer keys verified.","total_pages":pages_total,"pages_with_candidates":candidate_count,"sources":rows}
        (out/(s+".json")).write_text(json.dumps(obj,separators=(",",":")))
        print(s,len(segments),candidate_count,pages_total,flush=True)
if __name__=="__main__":main(*sys.argv[1:3])
