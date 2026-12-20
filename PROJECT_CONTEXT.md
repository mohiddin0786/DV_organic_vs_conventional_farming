# Project context (give this file to your coding agent)

## What this project is
Course project 41 (Data Visualization): **Organic vs Conventional Farming comparison**. Beginner level, solo, no fixed deadline.
Deliverable: a **Streamlit dashboard** comparing **cost, yield, income and soil health** between organic and conventional farming in India,
with per-hectare economics, a break-even chart, paired bars and box plots. Audience: extension officers and farmers.
Stack: Python, pandas, Seaborn, Streamlit. Also required: source code + README, data dictionary, 10-15 page technical report, demo video, final presentation.

## Grading guidance from the course (design around this)
- Five phases: problem framing, data acquisition/cleaning/documentation, analysis, visualization, evaluation/documentation/demo.
- Charts: match chart type to the question, **bars start at zero**, perceptually uniform colour scales, **show uncertainty**, linked filters/drill-downs, **colour-blind tested**.
- Evaluated on: data quality and documentation, correctness, **usability test with at least 5 target users**, performance, clarity of insights, reproducibility (code and environment in a repo).

## Key decisions already made (see docs/decisions_log.md)
1. Theme is organic vs conventional in general, not one region. Anchor dataset: the **FiBL SysCom long-term trial, Madhya Pradesh** (bioRe Kasrawad; cotton-soybean-wheat; 2007-2010 economics, soil to 2018). It is ONE research station: the dashboard must say so on screen.
2. Multi-location, per-hectare evidence comes from the **ICAR Base Paper on Organic Farming (2015)**, which summarises the Network Project on Organic Farming (NPOF).
3. One dataset per objective: cost/yield/income -> SRC01; soil -> SRC03/SRC04; multi-location yield trend and economics -> SRC07.
4. Every number must trace to a `source_id` in `docs/source_tracker.csv`. Untraceable claims stay out of charts.
5. The NPOF consolidated report (SRC05/06) carries a "no reproduction without written permission" notice: **do not transcribe its tables** until permission/instructor guidance is sorted.

## Folder map
- `docs/source_tracker.csv`: every source, access, permission note, status, verification note (read this first)
- `docs/data_dictionary.md`: target tidy schema `harmonized_long.csv` + harmonization rules (to fill in)
- `docs/decisions_log.md`: decisions with reasons (append new ones)
- `data/raw/`: originals, read-only (only SRC01 cost DOCX files are saved so far)
- `data/interim/`: extracted tables, one CSV per source table (see `data/interim/README.md`)
- `data/processed/`: **empty: target for harmonized_long.csv**
- `src/collect/`: extraction scripts (hand-transcribed values with source page noted)
- `src/process/`: `check_*.py` validation scripts (recompute headline % from tables and compare to paper text)
- `src/analysis/`, `src/viz/`, `app/`, `reports/`: empty, next phases

## Status
| Item | Status |
|---|---|
| SysCom yield, price, gross margin (Tables 2-4) | done, verified against paper text |
| SysCom cost line items (S2-S4) | done, sums match printed totals, gaps match paper (+38% cotton, +66% soybean, +49% wheat) |
| Soil health values printed in text (SOC stock, bulk density, pooled means, tests) | done |
| ICAR base paper multi-location tables | done (yield trend by organic year, economics summary, B:C) |
| SOC% and N% by cycle (SysCom), earthworm/microbial results | **only in figures**: need author data (draft in docs/data_request_draft.md) or approximate digitising, labelled approximate |
| DES Cost of Cultivation (conventional benchmark, SRC08) | **not downloaded** |
| APEDA state-wise organic area (SRC09) | **not downloaded** (optional national context map) |
| NPOF location-level yield and net returns (SRC05/06) | **not transcribed** (permission notice) |
| Lori et al. 2024 microbial biomass (SRC12) | **not read** |
| Optional farm surveys (SRC10 Koraput, SRC11 Uttarakhand) | optional |

## Facts and pitfalls the agent must respect
- **Systems**: BIODYN, BIOORG (organic group); CON, CONBtC (conventional group). Keep all four; do not silently average CON with CONBtC. CONBtC cycle 2 includes an extra wheat crop (wheat2), so its rotation totals are not directly comparable.
- **Periods**: cycle1 = 2007-08, cycle2 = 2009-10, plus the 4-year average. The soil study uses 6 two-year cycles to 2017-18.
- **Spread is SEM** (4 replicates x 2 strips), not SD. Never label error bars as SD.
- **Gross margin = revenue minus VARIABLE costs only** (no land, no fixed costs). Cost values are INR/ha, 2007-2010 nominal prices.
- **Organic cotton premium** was counted only in 2010 (Table 2), which drives the cycle 2 organic advantage.
- Trial yields are far above farmer yields in the region: say so, and use DES cost data as a conventional benchmark when available.
- **SOC**: organic > conventional only after ~8 years; topsoil SOC stock t/ha: BIODYN 23.6, BIOORG 22.8, CON 22.3, CONBT 17.6. Organic vs plain CON is only about +2% to +6%; the big gap is vs the low CONBT. Show all four systems.
- SOC vs yield R2 (0.82 organic, 0.22 conventional) rests on only 5 years: do not build a main chart on it.
- ICAR Table 2: printed mean row does not reproduce; **recompute** and show number of crops per year (crops drop out after year 4).
- ICAR B:C ratios are organic-only with a 20-25% premium assumed: not a comparison with conventional.
- ICAR net return +17% depends on the price premium assumption, which is the reason for a **break-even premium** chart.
- Cotton disagrees across trials: NPOF +8% to +14% vs SysCom cycle 1 -29%. Present as variation between trials, not as an error.
- An earlier pasted soil table (SOC 1.2-1.8% organic vs 0.4-0.6% conventional) is contradicted by the SysCom paper (pooled topsoil SOC 0.975%, start 0.5%). Do not use it.

## Next phase: processing (what to build)
1. Create `src/process/build_harmonized.py` that reads `data/interim/*.csv` and writes `data/processed/harmonized_long.csv` using the schema in `docs/data_dictionary.md` (source_id, system, crop, site, period, objective, metric, value, unit, spread, spread_type=sem, n, original_value, original_unit, page_or_table, notes). Fill in the harmonization rules section of the dictionary.
2. Add tests/asserts: no missing source_id, units consistent per metric, totals equal sums.
3. Analysis ideas (src/analysis): yield gap % by crop and cycle; cost per hectare by category (inputs vs labour); gross margin with and without premium; **break-even premium** p = (Y_con*P - C_con - Y_org*P + C_org) / Y_org per crop, using prices from SRC01 Table 2 and costs from S2-S4; SOC stock by system; multi-location yield trend from SRC07.
4. Then visualization (paired bars from zero, box plots only where replicate-level data exists, break-even chart), the Streamlit app, a 5-user usability test, report, demo.

## Run
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/collect/extract_src01_tables.py
python src/collect/extract_src01_cost_tables.py
python src/collect/extract_soil_sources.py
python src/collect/extract_src07_base_paper.py
python src/process/check_src01.py; python src/process/check_src01_costs.py; python src/process/check_soil.py; python src/process/check_src07.py
```
