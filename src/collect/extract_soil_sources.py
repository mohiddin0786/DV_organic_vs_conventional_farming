"""Transcribe soil-health numbers that are printed in the TEXT of SRC03 and SRC04 (figures are NOT digitised here).
SRC03: Singh et al. 2025, Soil Advances 4:100083 (CC BY-NC 4.0). SRC04: Mathur et al., Tropentag 2024 poster 785 (SOC 17 yrs).
Run: python src/collect/extract_soil_sources.py   ->  data/interim/SRC03_soil_values.csv, SRC03_system_effect_tests.csv, SRC04_poster2024_soc.csv
"""
import csv, os
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "data", "interim")
H = ["source_id","objective","system","depth","period","metric","value","unit","spread","spread_type","note"]
PM = "as_printed_plusminus_type_not_stated"
rows = []
def add(sid, obj, system, depth, period, metric, value, unit, spread="", st="", note=""):
    rows.append([sid, obj, system, depth, period, metric, value, unit, spread, st if spread != "" else "none", note])

# pre-trial baseline (SRC03 site description, citing Forster et al. 2013)
for metric, v, u in [("clay_content",600,"g/kg"),("ph_h2o",8.7,"pH"),("organic_carbon",5.0,"g/kg"),("olsen_p",7.0,"mg/kg")]:
    add("SRC03","soil_health","pre-trial (all plots)","not stated","2007 start",metric,v,u,note="baseline cited from Forster et al. 2013")
# topsoil SOC stock and bulk density, years 2016 and 2018 only
for s, v, e in [("BIODYN",23.6,0.23),("BIOORG",22.8,0.18),("CON",22.3,0.28),("CONBT",17.6,0.22)]:
    add("SRC03","soil_health",s,"0-20 cm","2016+2018","soc_stock",v,"t/ha",e,PM,"fixed-depth: SOC% x BD x depth")
for s, v, e in [("BIODYN",0.99,0.05),("BIOORG",1.02,0.05),("CON",1.13,0.03),("CONBT",1.01,0.04)]:
    add("SRC03","soil_health",s,"0-20 cm","2016+2018","bulk_density",v,"g/cm3",e,PM,"only CON differs significantly from the other three")
# means pooled over all four systems and all years (2007-2018)
for depth, soc, n, k, ph, ec in [("0-20 cm",0.975,0.09,10.35,8.2,0.23),("20-40 cm",0.748,0.08,11.66,8.3,0.22)]:
    add("SRC03","soil_health","all systems pooled",depth,"2007-2018","soc_pct",soc,"%")
    add("SRC03","soil_health","all systems pooled",depth,"2007-2018","total_n_pct",n,"%")
    add("SRC03","soil_health","all systems pooled",depth,"2007-2018","total_k",k,"g/kg",0.13,PM)
    add("SRC03","soil_health","all systems pooled",depth,"2007-2018","ph",ph,"pH")
    add("SRC03","soil_health","all systems pooled",depth,"2007-2018","ec",ec,"dS/m")
with open(os.path.join(OUT,"SRC03_soil_values.csv"),"w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(H); w.writerows(rows)
print("wrote SRC03_soil_values.csv", len(rows), "rows")

# Table 1 + text: effect of farming system
T = [("soc_pct","both depths","X2=8.15",0.04),("total_n_pct","both depths","X2=8.65",0.03),("total_p","both depths","F=0.26",0.85),("total_k","both depths","F=0.05",0.98),
     ("soc_pct","0-20 cm","X2=3.61",0.31),("total_n_pct","0-20 cm","X2=9.38",0.02),("total_p","0-20 cm","F=0.74",0.55),("total_k","0-20 cm","F=0.03",0.99),
     ("soc_pct","20-40 cm","X2=1.42",0.70),("total_n_pct","20-40 cm","X2=4.85",0.18),("total_p","20-40 cm","F=0.40",0.76),("total_k","20-40 cm","F=0.25",0.86),
     ("ph","both depths","X2=4.49",0.21),("ec","both depths","X2=1.60",0.66),
     ("bulk_density","0-20 cm (2016,2018)","F=5.32",0.002),("soc_stock","0-20 cm (2016,2018)","F=3.12",0.03)]
with open(os.path.join(OUT,"SRC03_system_effect_tests.csv"),"w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["source_id","variable","depth","statistic","p_value","significant_at_0.05","note"])
    for v,d,s,p in T: w.writerow(["SRC03",v,d,s,p,"yes" if p<0.05 else "no","effect of farming system (4 levels); mixed models"])
print("wrote SRC03_system_effect_tests.csv", len(T), "rows")

# SRC04 poster (values read from text; figure values are approximate "~" as printed)
P = [["SRC04","soil_health","organic","0-40 cm","2010-2021","soc_increase_approx",4,"mg/g","","none","printed as '~4 mg/g' (1 mg/g = 0.1 % SOC); total C minus inorganic C"],
     ["SRC04","soil_health","conventional","0-40 cm","2010-2021","soc_increase_approx",2,"mg/g","","none","printed as '~2 mg/g'"],
     ["SRC04","soil_health","organic","0-40 cm","5 yrs: 2010,2011,2015,2019,2022","soc_vs_cotton_yield_r2",0.82,"R2","","none","P<0.05; only 5 data points; poster says each +1 mg/g SOC -> +456 kg/ha cotton (system not unambiguous in extracted text)"],
     ["SRC04","soil_health","conventional","0-40 cm","5 yrs: 2010,2011,2015,2019,2022","soc_vs_cotton_yield_r2",0.22,"R2","","none","P>0.05; only 5 data points"],
     ["SRC04","soil_health","organic vs conventional","topsoil","year 12","bulk_density_difference","lower in organic","","","none","P=0.03; year 14/15 no difference; year 17 P=0.07 (values only in figure)"]]
for crop, org, con in [("cotton",100,175),("wheat1",70,150),("soybean",30,30),("wheat2",50,150)]:
    P.append(["SRC04","inputs_context","organic","","annual","n_input_"+crop,org,"kg/ha","","none","poster table"])
    P.append(["SRC04","inputs_context","conventional","","annual","n_input_"+crop,con,"kg/ha","","none","poster table"])
for crop, org in [("cotton",13.8),("wheat1",11.6),("soybean",4.3),("wheat2",10.3)]:
    P.append(["SRC04","inputs_context","organic","","annual","compost_"+crop,org,"t/ha","","none","conventional: NA; conventional got 7.1 t/ha FYM every 2nd year in years 0-11"])
with open(os.path.join(OUT,"SRC04_poster2024_soc.csv"),"w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(H); w.writerows(P)
print("wrote SRC04_poster2024_soc.csv", len(P), "rows")
