# Google Sheets

Paste into cell A1 of an empty sheet. `IMPORTDATA` fetches a public CSV and fills the cells below and to the right.

Monthly credits retired, total and per registry, 2016 onward. This address stays the same and gets a new row each month:

```
=IMPORTDATA("https://offsetmap.com/blog/data/retirements-monthly.csv", ",", "en_US")
```

Credits issued and retired per registry (Ledger "carbon credit statistics" article):

```
=IMPORTDATA("https://offsetmap.com/blog/carbon-credit-statistics/carbon-credit-statistics-totals.csv", ",", "en_US")
```

If your sheet uses a decimal comma (Spanish, Portuguese, Indonesian, French and others), separate the arguments with `;`:

```
=IMPORTDATA("https://offsetmap.com/blog/data/retirements-monthly.csv"; ","; "en_US")
```

Notes

- `","` is the separator inside the CSV and `"en_US"` tells Sheets that the file uses decimal points, whatever the locale of your sheet.
- The monthly file answered HTTP 200 with CSV text on 2026-12-27. The formulas themselves were not run inside Google Sheets when this page was edited.
- Google refreshes `IMPORTDATA` about hourly; the Ledger files change only when an article or a data revision is published.
- Reuse terms: link to the Ledger page the file came from (see the main README).
- Single-project checks (a registry ID such as `VCS1477`) are on the lookup page: <https://offsetmap.com/tools/carbon-credit-project-lookup?src=github>
