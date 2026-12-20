"""Recompute the mean row of Table 2 from the transcribed crop rows and compare with the printed mean row."""
import csv, os, statistics as st
D = os.path.join(os.path.dirname(__file__), "..", "..", "data", "interim")
rows = list(csv.DictReader(open(os.path.join(D,"SRC07_table2_yield_trend.csv"),encoding="utf-8")))
printed = {int(r["organic_year"]): float(r["printed_mean_pct"]) for r in csv.DictReader(open(os.path.join(D,"SRC07_table2_printed_mean_row.csv"),encoding="utf-8"))}
print(f"{'organic year':>12s}{'crops':>7s}{'recomputed':>12s}{'wtd by n':>10s}{'printed':>9s}")
for yr in range(1,8):
    r = [x for x in rows if int(x["organic_year"])==yr]
    vals = [float(x["pct_change_vs_inorganic"]) for x in r]
    w = [int(x["n_observations"]) for x in r]
    print(f"{yr:>12d}{len(r):>7d}{st.mean(vals):>11.1f}%{sum(v*k for v,k in zip(vals,w))/sum(w):>9.1f}%{printed[yr]:>8.1f}%")
bc = [float(x["bc_ratio"]) for x in csv.DictReader(open(os.path.join(D,"SRC07_bc_ratios_organic_only.csv"),encoding="utf-8"))]
print(f"\nB:C ratios: {len(bc)} systems, min {min(bc)}, median {st.median(bc)}, max {max(bc)}, below 1.0: {sum(b<1 for b in bc)}")
