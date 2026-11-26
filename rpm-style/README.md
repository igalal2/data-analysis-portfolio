# Retail Performance Summary (RPM-style), sample

An Excel workbook that turns store-level target vs actual data into a daily performance summary: store ranking, region and area roll-up, top and lowest stores, and change versus the last report.

All data is randomly generated for a fictional retail chain. No real company, client, store, partner or employee data. No macros.

Sheets: Home (date and thresholds, blue cells are inputs), Data (store targets and actuals), Store (Vs %, change, rank, status, all formulas), Region_Area (SUMIF roll-up and chart), Top_Least (LARGE/SMALL with INDEX/MATCH).

`python3 build.py` regenerates the workbook with new random data.

The sample workbook is not stored in this repository. Run `python3 build.py` to generate `RPM_Style_Performance_Summary_SAMPLE.xlsx`.
