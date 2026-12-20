"""Check 1: line items add up to the printed total. Check 2: compare conventional-vs-organic cost gap with the paper text (+38% cotton, +66% soybean, +49% wheat)."""
import csv, os, collections as C
D = os.path.join(os.path.dirname(__file__), "..", "..", "data", "interim")
r = list(csv.DictReader(open(os.path.join(D, "SRC01_cost_tables_long.csv"), encoding="utf-8")))
sums, tot = C.defaultdict(float), {}
for x in r:
    k = (x["crop"], x["system"])
    if x["cost_category"] == "total": tot[k] = float(x["value"])
    else: sums[k] += float(x["value"])
print("Check 1: sum of line items vs printed total")
for k in sorted(tot):
    print(f"  {k[0]:8s}{k[1]:8s} items {sums[k]:9.0f}  total {tot[k]:9.0f}  diff {sums[k]-tot[k]:+6.0f}")
print("\nCheck 2: conventional vs organic variable cost")
for crop, paper in [("cotton",38),("soybean",66),("wheat",49)]:
    o = (tot[(crop,"BIODYN")]+tot[(crop,"BIOORG")])/2; c = (tot[(crop,"CON")]+tot[(crop,"CONBtC")])/2
    print(f"  {crop:8s} conventional {((c/o)-1)*100:+.1f}%   paper +{paper}%")
