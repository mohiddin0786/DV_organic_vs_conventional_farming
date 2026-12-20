"""Transcribe the multi-location summary numbers from ICAR 'Base Paper on Organic Farming' (2015), which summarises the
Network Project on Organic Farming (NPOF, 13 centres). Values copied by hand from the PDF text.
Run: python src/collect/extract_src07_base_paper.py -> data/interim/SRC07_*.csv
"""
import csv, os
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "data", "interim")
def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print("wrote", name, len(rows), "rows")

# Table 2: crop, n observations, mean organic yield kg/ha, % change vs inorganic in organic year 1..7 (None = not given)
T2 = [("Basmati rice",67,3099,[-13,-14,-3,2,2,8,7]), ("Rice",56,3639,[-12,-13,5,2,1,2,1]),
      ("Wheat",56,2952,[-15,-9,-7,-3,-7,-13,-4]), ("Maize",55,4541,[-5,9,4,0,3,10,16]),
      ("Green gram",12,905,[None,-4,None,-9,3,13,13]), ("Chickpea",25,1269,[-10,5,9,3,0,1,5]),
      ("Soybean",58,1697,[1,1,5,0,3,0,12]), ("Cotton",29,1243,[8,9,11,12,11,14,12]),
      ("Garlic",9,7878,[-10,-19,8,15,None,None,None]), ("Cauliflower",12,10683,[-8,-8,4,2,None,None,None]),
      ("Tomato",11,20577,[-13,-13,-30,-28,35,26,20])]
PRINTED_MEAN = [-6.7,-4.8,0,1,8.4,5.6,9.0]
rows = []
for crop, n, mean_y, trend in T2:
    for yr, v in enumerate(trend, start=1):
        if v is None: continue
        rows.append(["SRC07","Table 2",crop,n,mean_y,"kg/ha",yr,v,"% vs inorganic","across NPOF centres; organic-management year since start"])
write("SRC07_table2_yield_trend.csv",
      ["source_id","table","crop","n_observations","mean_organic_yield","yield_unit","organic_year","pct_change_vs_inorganic","pct_unit","note"], rows)
write("SRC07_table2_printed_mean_row.csv", ["source_id","organic_year","printed_mean_pct"], [["SRC07",i+1,v] for i,v in enumerate(PRINTED_MEAN)])

# Economics text (section 3) and research summary bullets
E = [("net_return_difference_organic_vs_inorganic",17,"%","across NPOF locations, assuming 20-25% price premium for organic"),
     ("cost_of_cultivation_difference_organic_vs_inorganic",13,"%","organic higher, mainly handling of bulky manures"),
     ("soc_increase_organic_vs_inorganic",22,"%","over 6 years (research summary bullet)"),
     ("organic_nutrient_source_share_of_operational_cost_min",28,"%","organic cultivation, across crops"),
     ("organic_nutrient_source_share_of_operational_cost_max",85,"%","organic cultivation, across crops"),
     ("nonorganic_nutrient_source_share_of_operational_cost_min",16,"%","non-organic cultivation"),
     ("nonorganic_nutrient_source_share_of_operational_cost_max",68,"%","non-organic cultivation")]
write("SRC07_economics_summary.csv", ["source_id","metric","value","unit","condition"], [["SRC07",*e] for e in E])

# yield advantage/reduction after 8th cycle (ranges, across locations)
Y = [("advantage","Basmati rice, soybean, garlic, groundnut, cauliflower, tomato",4,6),
     ("advantage","Green gram, onion, chilli, cabbage, turmeric",7,14),
     ("reduction","Wheat, mustard, lentil, potato, French bean",5,8)]
write("SRC07_yield_after_8th_cycle.csv", ["source_id","direction","crops","pct_min","pct_max"], [["SRC07",*y] for y in Y])

# B:C ratios (organic systems only, 20-25% premium assumed, mean over years and locations). Location per row not given.
BC = [("Babycorn-Potato-Greengram",2.38),("Brinjal-Sunflower",1.41),("Cabbage-Radish-Capsicum",0.81),("Cauliflower-Radish-Tomato",1.42),
 ("French bean-Cauliflower-French bean",0.86),("Ginger",1.97),("Groundnut-Sorghum",3.52),("Maize-Cotton",2.60),("Maize-Garlic",1.83),
 ("Maize-Mustard-Radish-Green gram",1.87),("Maize-Potato-Okra",1.73),("Potato-Chickpea",3.06),("Rice-Berseem",3.46),("Rice-Carrot",4.34),
 ("Rice-French bean",3.18),("Rice-Mustard (entry 1)",1.04),("Rice-Potato",2.06),("Rice-Potato-Okra",3.34),("Rice-Barley+Mustard-Green gram",1.90),
 ("Rice-Lentil-Sesbania(GM)",0.97),("Rice-Mustard-Sesbania(GM)",1.19),("Rice-Pea(veg)-Sesbania(GM)",2.16),("Rice-Dolichos bean",0.94),
 ("Rice-Groundnut",1.35),("Rice-Maize",1.12),("Rice-Mustard (entry 2)",0.75),("Rice-Pea-Sorghum(F)",2.99),("Rice-Potato-Radish",1.91),
 ("Rice-Wheat-Sesbania(GM)",1.35),("Sorghum(F)-Pea-Okra",2.69),("Soybean-Wheat",3.00),("Soybean-Berseem",1.58),("Soybean-Chickpea",2.11),
 ("Soybean-Isabgol",2.44),("Soybean-Mustard",1.94),("Turmeric",1.91),("Turmeric+Onion",1.26)]
write("SRC07_bc_ratios_organic_only.csv", ["source_id","cropping_system","bc_ratio","note"],
      [["SRC07",s,v,"organic only; assumes 20-25% premium; mean over years and locations; not a comparison with inorganic"] for s,v in BC])
