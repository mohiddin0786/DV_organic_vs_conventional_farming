"""Transcribe Tables 2, 3, 4 of Forster et al. 2013 (PLoS One 8(12):e81039, CC BY) into tidy CSVs.
Values were copied by hand from the open-access article (PMC3852008). Run: python src/collect/extract_src01_tables.py
Output: data/interim/SRC01_table2_prices.csv, SRC01_table3_yield.csv, SRC01_table4_gross_margin.csv
"""
import csv, os
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "data", "interim")
SYSTEM_GROUP = {"BIODYN": "organic", "BIOORG": "organic", "CON": "conventional", "CONBtC": "conventional"}
CROPS = ["seed_cotton", "wheat2", "soybean", "wheat", "total_rotation"]

# value, letter, sem  (None where the paper gives no value)
# order per system: seed_cotton, wheat2, soybean, wheat, total_rotation
T3 = {  # yield, kg/ha
 "cycle1 (2007-08)": {
  "BIODYN": [(2047,"c",68), None, (1399,"a",158), (2997,"c",153), (6443,"b",104)],
  "BIOORG": [(2072,"c",49), None, (1536,"a",192), (2831,"c",121), (6440,"b",187)],
  "CON":    [(2700,"b",141), None, (1483,"a",155), (4262,"a",221), (8444,"a",146)],
  "CONBtC": [(3133,"a",176), None, (1473,"a",195), (3730,"b",272), (8336,"a",254)]},
 "cycle2 (2009-10)": {
  "BIODYN": [(1894,"a",108), None, (1807,"ab",87), (3338,"a",207), (7039,"b",268)],
  "BIOORG": [(1942,"a",103), None, (1739,"b",117), (3303,"a",191), (6984,"b",239)],
  "CON":    [(1614,"a",43), None, (1993,"a",108), (3273,"a",175), (6880,"b",119)],
  "CONBtC": [(1834,"(a)",179), (1573,"",169), (1997,"a",161), (3481,"a",182), (8885,"a",390)]},
 "average 2007-10": {
  "BIODYN": [(1971,"",64), None, (1603,"",104), (3167,"",132), (6741,"",270)],
  "BIOORG": [(2007,"",56), None, (1638,"",114), (3067,"",125), (6712,"",257)],
  "CON":    [(2157,"",157), None, (1738,"",113), (3767,"",187), (7662,"",455)],
  "CONBtC": [(2484,"",207), (787,"",None), (1735,"",140), (3605,"",161), (8610,"",376)]},
}
T4 = {  # gross margin, INR/ha
 "cycle1 (2007-08)": {
  "BIODYN": [(38243,"c",2226), None, (19211,"",4210), (26044,"c",1584), (83498,"b",8021)],
  "BIOORG": [(38676,"c",1203), None, (21830,"",4858), (24420,"c",1291), (84926,"b",8268)],
  "CON":    [(51792,"b",2779), None, (18401,"",4093), (37099,"a",2221), (107292,"a",4546)],
  "CONBtC": [(60811,"a",4851), None, (18147,"",4719), (31361,"b",2832), (110319,"a",8308)]},
 "cycle2 (2009-10)": {
  "BIODYN": [(62786,"a",7217), None, (32176,"",1683), (30764,"a",2374), (125726,"a",6721)],
  "BIOORG": [(64490,"a",6714), None, (30812,"",2278), (30443,"a",2181), (125745,"a",9354)],
  "CON":    [(42962,"b",4653), None, (28949,"",3724), (24773,"b",2028), (96683,"b",6701)],
  "CONBtC": [(43810,"(b)",2995), (4837,"",2190), (29399,"",4644), (27037,"b",2117), (105082,"b",5232)]},
 "average 2007-10": {
  "BIODYN": [(50514,"",4918), None, (25694,"ab",2758), (28404,"",1507), (104612,"",7461)],
  "BIOORG": [(51583,"",4789), None, (26321,"a",2865), (27432,"",1450), (105335,"",7008)],
  "CON":    [(47377,"",2852), None, (23675,"b",2780), (30936,"",2155), (101988,"",3089)],
  "CONBtC": [(52310,"",3165), (2418,"",None), (23773,"b",3311), (29199,"",1797), (107701,"",3849)]},
}
T2 = [  # year, cotton INR/kg, premium INR/kg, premium_considered, soybean, wheat, labour INR/h
 (2007,23.3,4.7,"no",15.5,10.4,7.5),(2008,26.8,3.3,"no",20.0,11.0,9.0),
 (2009,31.5,3.3,"no",22.5,12.0,11.3),(2010,49.0,4.0,"yes",22.5,12.0,12.5)]

def write(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print("wrote", name, len(rows), "rows")

def long_rows(table, tname, unit):
    rows = []
    for period, systems in table.items():
        for system, cells in systems.items():
            for crop, cell in zip(CROPS, cells):
                if cell is None: continue
                v, letter, sem = cell
                note = ""
                if crop == "wheat2": note = "second wheat after early-uprooted Bt cotton (CONBtC only)"
                if period.startswith("average") and crop == "wheat2": note += "; shown in brackets in paper (average over 4 yrs incl. years without wheat2)"
                if system == "CONBtC" and period.startswith("cycle2") and crop == "total_rotation": note = "includes wheat2"
                if crop == "total_rotation": note = (note + "; " if note else "") + "sum over crops in rotation"
                rows.append(["SRC01", tname, system, SYSTEM_GROUP[system], period, crop, v, unit,
                             "" if sem is None else sem, "sem" if sem is not None else "none",
                             letter, note])
    return rows

HDR = ["source_id","table","system","system_group","period","crop","value","unit","spread","spread_type","tukey_letter","note"]
write("SRC01_table3_yield.csv", HDR, long_rows(T3, "Table 3", "kg/ha"))
write("SRC01_table4_gross_margin.csv", HDR, long_rows(T4, "Table 4", "INR/ha"))
write("SRC01_table2_prices.csv",
      ["source_id","year","cotton_inr_per_kg","organic_cotton_premium_inr_per_kg","premium_used_in_calcs","soybean_inr_per_kg","wheat_inr_per_kg","labour_inr_per_hour"],
      [["SRC01",*r] for r in T2])
