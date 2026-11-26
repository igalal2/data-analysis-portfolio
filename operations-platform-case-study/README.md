# Case Study: Administrative Operations Platform

**Role:** Data analyst and product owner, Administrative Operations, Madkour
**Type:** Internal web platform (local-first, role-based)
**Note:** This write-up is a design and process summary. It contains no company figures, employee names, credentials or screenshots of real data.

## Problem

Administrative Operations ran material requests, stock checks, utility meter readings and spend reporting across separate spreadsheets, standalone HTML dashboards and the ERP. The same item could appear under different names, approvals lived in email, and numbers in different reports did not always agree. Managers could not tell quickly what had been ordered, received and paid.

## Goal

One platform with a single source of truth for four jobs:

1. **Material catalog and request drafts.** Search the item catalog (Arabic and English), build a draft request with code, unit and quantity, and send it through approval.
2. **Approval workflow.** Draft, first approver, second approver, approved, sent. The person who prepares a request cannot approve it. Skipping a level is a setting and every skip is logged with a reason.
3. **Finance view.** Compare purchase-order amounts, receipts, invoices and payments without mixing them up, with drill-down from category to supplier to PO.
4. **Meters.** Electricity and water readings by building and period, with charts, data-quality flags and follow-up tasks.

## Key design decisions

- **Evidence over assumption.** A purchase order is only "paid" when the PO, the warehouse receipt and the payment all exist. The UI labels the figure "PO lines amount", never "spend".
- **Exact keys, not fuzzy text.** Items join on code, unit and warehouse identity. Description similarity is a search aid only, never a merge rule.
- **Money as decimals.** All financial arithmetic uses decimal types, never floats.
- **Honest freshness.** A "Live" badge was replaced by the time of the last successful import, so users see how old the data is.
- **No legacy shortcuts.** Rules from the old dashboards were deliberately not carried over: consumption estimated as receipts divided by a fixed number of months, default quotas, and matching on the first characters of a description. Each was replaced by a documented, explainable rule.
- **Access by role, not by name.** Departments map to people through a grants table and an admin screen. No names are hard-coded.
- **Originals stay untouched.** Source Excel files and the ERP are read-only inputs. The platform works on derived snapshots.

## How it was built and verified

- Python backend with SQLite stores per domain (catalog, finance, follow-ups, access), plain HTML/JavaScript front end, runs locally with a preflight check that refuses to start without real sources.
- Work split into small, bounded tasks, each finished only when the screen was verified in a real browser, not just by passing tests.
- Two test tiers: a fast group (under about 20 seconds) after each change, and a full run before handoff. Test evidence is saved per run so earlier proof is never overwritten.
- A written handoff file and a dated session log so work can move between machines and between AI coding assistants without losing state. Databases and credentials never move between machines.
- Permission tests for every new module and correctness tests for every computed figure.

## Outcomes (qualitative)

- Material requests became a traceable draft-to-approval flow with an audit trail.
- Finance views separate ordered, received, invoiced and paid amounts.
- Catalog search handles Arabic/English variants and shows why a result matched.
- Meter readings gained quality checks and one-click follow-up tasks.

## What I would do next

- Move the project to version control with a clear branch policy.
- Add the automatic stock refresh and the need-calculation module.
- Provide the English interface alongside Arabic.

## Skills shown

Requirements gathering, workflow and permission design, data modelling, ERP data reconciliation, SQL/SQLite, Python, dashboards, test discipline, documentation.

See also: [exec-dashboard](../exec-dashboard) for a synthetic version of the finance view.
