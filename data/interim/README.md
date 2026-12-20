# data/interim: extracted source tables (one CSV per source table)
All created by scripts in src/collect/. Values were checked by scripts in src/process/check_*.py. Do not edit by hand: change the script and re-run.

| file | source | what it holds | unit / note |
|---|---|---|---|
| SRC01_table2_prices.csv | Forster 2013 Table 2 | crop prices, organic cotton premium, labour rate, 2007-2010 | INR/kg, INR/h; premium counted in calculations only in 2010 |
| SRC01_table3_yield.csv | Forster 2013 Table 3 | yield by system x crop x period | kg/ha; spread = SEM; Tukey letters |
| SRC01_table4_gross_margin.csv | Forster 2013 Table 4 | gross margin by system x crop x period | INR/ha; variable costs only; SEM |
| SRC01_cost_tables_long.csv | Forster 2013 Tables S2-S4 | variable cost line items per crop and system | INR/ha, mean 2007-2010; includes a 'total' row per group |
| SRC03_soil_values.csv | Singh 2025 | SOC stock, bulk density, pooled SOC/N/K/pH/EC, baseline | topsoil unless stated |
| SRC03_system_effect_tests.csv | Singh 2025 Table 1 | significance of farming-system effect | p-values |
| SRC04_poster2024_soc.csv | Mathur 2024 poster | approximate SOC gain, SOC-yield R2, inputs | approximate; R2 based on 5 years |
| SRC07_table2_yield_trend.csv | ICAR base paper Table 2 | % yield change vs inorganic by crop and organic year, multi-location | use recomputed means, not the printed mean row |
| SRC07_table2_printed_mean_row.csv | same | the printed mean row (for comparison only) | does not reproduce |
| SRC07_economics_summary.csv | ICAR base paper s.3 | net return +17%, cost +13%, SOC +22% | assumes 20-25% premium |
| SRC07_yield_after_8th_cycle.csv | ICAR base paper | yield gain/loss ranges by crop group | after 8th cycle |
| SRC07_bc_ratios_organic_only.csv | ICAR base paper | B:C of 37 organic cropping systems | NOT an organic vs conventional comparison |
