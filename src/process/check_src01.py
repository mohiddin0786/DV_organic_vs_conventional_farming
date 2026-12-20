"""Sanity check: recompute headline % differences from the transcribed tables and compare with figures printed in the paper text."""
import csv, os, statistics as st
D = os.path.join(os.path.dirname(__file__), "..", "..", "data", "interim")
def load(n): return list(csv.DictReader(open(os.path.join(D, n), encoding="utf-8")))
def grp(rows, period, crop, group):
    return st.mean(float(r["value"]) for r in rows if r["period"].startswith(period) and r["crop"] == crop and r["system_group"] == group)
Y, G = load("SRC01_table3_yield.csv"), load("SRC01_table4_gross_margin.csv")
# (label, table, period, crop, which, paper value %). which: 'con_vs_org' = conventional relative to organic; 'org_vs_con'
checks = [
 ("cotton yield cycle1: org vs con (paper -29%)", Y, "cycle1", "seed_cotton", "org_vs_con", -29),
 ("wheat yield cycle1: org vs con (paper -27%)",  Y, "cycle1", "wheat",       "org_vs_con", -27),
 ("cotton yield cycle1: con vs org (paper +42%)", Y, "cycle1", "seed_cotton", "con_vs_org", 42),
 ("wheat yield cycle1: con vs org (paper +37%)",  Y, "cycle1", "wheat",       "con_vs_org", 37),
 ("total gross margin cycle1: con vs org (paper +29%)", G, "cycle1", "total_rotation", "con_vs_org", 29),
 ("total gross margin cycle2: org vs con (paper +25%)", G, "cycle2", "total_rotation", "org_vs_con", 25),
 ("wheat gross margin cycle1: org vs con (paper -26%)", G, "cycle1", "wheat", "org_vs_con", -26),
 ("wheat gross margin cycle2: org vs con (paper +18%)", G, "cycle2", "wheat", "org_vs_con", 18),
]
print(f"{'check':58s}{'computed':>10s}{'paper':>8s}")
for label, tab, per, crop, which, paper in checks:
    o, c = grp(tab, per, crop, "organic"), grp(tab, per, crop, "conventional")
    pct = (o/c - 1)*100 if which == "org_vs_con" else (c/o - 1)*100
    print(f"{label:58s}{pct:+9.1f}%{paper:+7d}%")
