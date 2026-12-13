# Google Sheets

Paste into cell A1 of an empty sheet. `IMPORTDATA` fetches a public CSV and fills the cells below and to the right.

Monthly credits retired, total and per registry, 2016 onward (Ledger "November 2026" article):

```
=IMPORTDATA("https://offsetmap.com/blog/carbon-credit-retirements-november-2026/carbon-credit-retirements-november-2026-tiles.csv")
```

Credits issued and retired per registry (Ledger "carbon credit statistics" article):

```
=IMPORTDATA("https://offsetmap.com/blog/carbon-credit-statistics/carbon-credit-statistics-totals.csv")
```

Notes

- Both URLs answered HTTP 200 with CSV text on 2026-12-13. The formulas themselves were not run inside Google Sheets when this folder was prepared.
- Google refreshes `IMPORTDATA` about hourly; the Ledger files change only when an article or a data revision is published.
- Reuse terms: link to the Ledger page the file came from (see the main README).
- Single-project checks (a registry ID such as `VCS1477`) are on the lookup page: <https://offsetmap.com/tools/carbon-credit-project-lookup?src=github>
