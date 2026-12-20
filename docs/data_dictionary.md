# Data dictionary

## Target table: `data/processed/harmonized_long.csv` (tidy / long format)

| column | type | description |
|---|---|---|
| source_id | str | Links to `source_tracker.csv` |
| system | str | organic, biodynamic, conventional, bt_conventional, integrated |
| crop | str | cotton, soybean, wheat, chickpea, ... |
| site | str | e.g. bioRe Kasrawad MP; NPOF centre name |
| period | str | year or crop cycle (e.g. 2007-08, cycle1) |
| objective | str | cost, yield, income, soil_health, per_ha_economics |
| metric | str | e.g. total_cost, yield, gross_margin, soc, earthworms |
| value | float | harmonized value |
| unit | str | harmonized unit (INR/ha, kg/ha, %, mg/g, count/m2) |
| spread | float | SD or SE if reported |
| spread_type | str | sd, se, none |
| n | int | replicates/farms if reported |
| original_value | str | value as printed in the source |
| original_unit | str | unit as printed in the source |
| page_or_table | str | where it came from (e.g. Table 3, p. 7) |
| notes | str | conversions, price year, caveats |

## Harmonization rules (fill in as decided)
- Currency/price year: TBD
- Area unit: per hectare
- Yield unit: kg/ha
- Soil depth conventions: TBD
