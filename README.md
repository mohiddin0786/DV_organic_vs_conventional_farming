# Organic vs Conventional Farming: Evidence Dashboard (Project 41)

Compare cost, yield, income and soil health between organic and conventional farming in India,
with per-hectare economics and a break-even view. Output: Streamlit dashboard for extension officers and farmers.

Stack: Python, pandas, Seaborn, Streamlit. Solo project. Deadline: TBD.

## Pipeline (one folder per phase)

| Phase | What happens | Where |
|---|---|---|
| 1. Collection | Find sources, log them, save originals untouched | `data/raw/`, `docs/source_tracker.csv`, `src/collect/` |
| 2. Processing | Extract tables, clean, harmonize units/years, one tidy table | `data/interim/`, `data/processed/`, `src/process/` |
| 3. Analysis | Per-hectare economics, yield gap, SOC change, break-even premium | `src/analysis/` |
| 4. Visualization | Charts + Streamlit app | `src/viz/`, `app/`, `reports/figures/` |
| 5. Evaluation | 5-user usability test, report, demo | `reports/technical_report/`, `docs/` |

## Rules
1. `data/raw/` is never edited. Every file there has a row in `docs/source_tracker.csv`.
2. Every number in `data/processed/` traces back to a `source_id`.
3. Claims that cannot be traced to a primary source get status `unverified` and stay out of charts.
4. Dashboard states its coverage on screen (site, years, crops). No "all India" claims from single-site data.
5. Record choices in `docs/decisions_log.md`.

## Reproducing
```
pip install -r requirements.txt
python src/process/build_harmonized.py     # (to be written in phase 2)
streamlit run app/app.py                    # (to be written in phase 4)
```
