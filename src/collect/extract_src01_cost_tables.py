"""Parse Tables S2-S4 (variable production costs per crop) of Forster et al. 2013 from the raw DOCX files.
Footnote markers are superscript runs and are dropped, so '1073^6^' becomes 1073.
Run: python src/collect/extract_src01_cost_tables.py  ->  data/interim/SRC01_cost_tables_long.csv
"""
import csv, os, re
from docx import Document
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
RAW = os.path.join(ROOT, "data", "raw", "syscom_mp")
OUT = os.path.join(ROOT, "data", "interim", "SRC01_cost_tables_long.csv")
FILES = [("S2","cotton","SRC01_TableS2_cotton_costs.docx"),("S3","soybean","SRC01_TableS3_soybean_costs.docx"),("S4","wheat","SRC01_TableS4_wheat_costs.docx")]
SYSTEMS = ["BIODYN","BIOORG","CON","CONBtC"]
GROUP = {"BIODYN":"organic","BIOORG":"organic","CON":"conventional","CONBtC":"conventional"}

def cell_text(cell):
    parts = []
    for p in cell.paragraphs:
        for r in p.runs:
            if r.font.superscript: continue
            parts.append(r.text)
    return "".join(parts).strip()
def to_num(s):
    s = re.sub(r"[\\'\u2019\u00a0\s,]", "", s)
    return float(s) if s else None

rows = []
for tab, crop, fn in FILES:
    t = Document(os.path.join(RAW, fn)).tables[0]
    category = ""
    for tr in t.rows:
        cells = [cell_text(c) for c in tr.cells]
        label = cells[1] or cells[0]
        nums = []
        for c in cells[2:]:
            try: v = to_num(c)
            except ValueError: v = None
            if v is not None: nums.append(v)
        if cells[0] in ("Input costs","Labor costs") and not nums:
            category = "input" if cells[0] == "Input costs" else "labor"; continue
        if len(nums) != 4: continue
        is_total = cells[0].startswith("Total")
        for s, v in zip(SYSTEMS, nums):
            rows.append(["SRC01", "Table "+tab, crop, s, GROUP[s], "total" if is_total else category,
                         "Total variable costs" if is_total else label, v, "INR/ha", "mean 2007-2010 (4 yrs)",
                         "paper reports mean variable costs per crop; labour valued at market wages; organic manure prep time included"])
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["source_id","table","crop","system","system_group","cost_category","cost_item","value","unit","period","note"])
    w.writerows(rows)
print("wrote", os.path.basename(OUT), len(rows), "rows")
