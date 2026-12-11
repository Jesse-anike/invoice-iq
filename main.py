from __future__ import annotations
import argparse,json,re
from pathlib import Path
from ai_client import complete
def money(value): return round(float(value.replace(",","")),2)
def extract_invoice(text: str) -> dict:
 def find(pattern):
  m=re.search(pattern,text,re.I|re.M); return m.group(1).strip() if m else None
 invoice=find(r"(?:invoice\s*(?:no|number|#)?)\s*[:#-]?\s*([A-Z0-9-]+)")
 vendor=next((x.strip() for x in text.splitlines() if x.strip() and not re.search(r"invoice|date|due|subtotal|tax|total",x,re.I)),None)
 date=find(r"(?:invoice\s+date|date)\s*[:#-]?\s*(\d{4}-\d{2}-\d{2}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})")
 subtotal=find(r"\bsubtotal\s*[:$ ]+([0-9,]+\.\d{2})"); tax=find(r"\btax\s*[:$ ]+([0-9,]+\.\d{2})"); total=find(r"\b(?:grand\s+)?total\s*[:$ ]+([0-9,]+\.\d{2})")
 amounts={k:money(v) if v else None for k,v in [("subtotal",subtotal),("tax",tax),("total",total)]}
 check=None if any(v is None for v in amounts.values()) else abs(amounts["subtotal"]+amounts["tax"]-amounts["total"])<=0.01
 return {"invoice_number":invoice,"vendor":vendor,"invoice_date":date,**amounts,"arithmetic_valid":check,"needs_review":invoice is None or total is None or check is False}
def ai_extract(text: str) -> str:
 schema='{"invoice_number":null,"vendor":null,"invoice_date":null,"due_date":null,"currency":null,"line_items":[],"subtotal":null,"tax":null,"total":null}'
 return complete("Extract invoice data as JSON matching this schema; use null for unknowns and do not guess. Schema: "+schema+"\n\nINVOICE TEXT:\n"+text,"You extract invoice fields accurately. Return JSON only.")
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); e=s.add_parser("extract"); e.add_argument("file"); e.add_argument("--ai",action="store_true"); a=p.parse_args(); text=Path(a.file).read_text(); print(ai_extract(text) if a.ai else json.dumps(extract_invoice(text),indent=2))
if __name__=="__main__":main()
