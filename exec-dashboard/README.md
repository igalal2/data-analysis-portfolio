# Executive Spend & Inventory Dashboard (sample)

A single-file, bilingual (English / Arabic, RTL) dashboard for administrative operations spend and inventory control.

**All data is randomly generated.** The company "Northwind Facilities Co." is fictional. No real company, client or employee data is included.

## What it shows
- Cockpit: budget, actual, budget used, variance; monthly spend; spend by category; 3-way match compliance; goods-received-not-invoiced aging
- Budget vs actual by category with consumption bars
- Supplier Pareto (top suppliers, cumulative share)
- Inventory: reorder status, out-of-stock count, stock value, live filter

## Run
Open `Executive_Dashboard_Sample.html` in a browser. Chart.js is inlined, so it works offline.

## Rebuild with new random data
`python3 build.py` (reads `template.html`, writes the HTML).
