"""Derived comparisons from the transcribed soil values, to see what the headline claims rest on."""
import csv, os
D = os.path.join(os.path.dirname(__file__), "..", "..", "data", "interim")
r = [x for x in csv.DictReader(open(os.path.join(D,"SRC03_soil_values.csv"),encoding="utf-8")) if x["metric"]=="soc_stock"]
v = {x["system"]: float(x["value"]) for x in r}
org = (v["BIODYN"]+v["BIOORG"])/2; con = (v["CON"]+v["CONBT"])/2
print("SOC stock topsoil, t/ha:", v)
print(f"organic mean {org:.2f} vs conventional mean {con:.2f}: {(org/con-1)*100:+.1f}%  (paper text: ~+13%)")
for o in ("BIODYN","BIOORG"):
    for c in ("CON","CONBT"):
        print(f"  {o} vs {c}: {(v[o]/v[c]-1)*100:+.1f}%")
