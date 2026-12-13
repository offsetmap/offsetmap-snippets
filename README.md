# offsetmap-snippets

Small, copy-paste tools for checking carbon credit projects and reading public carbon credit retirement data. They use the public registry numbers OffsetMap publishes; nothing here needs an account or an API key.

Free project lookup: <https://offsetmap.com/tools/carbon-credit-project-lookup?src=github>

## What is in the folder

| Path | What it does |
|------|--------------|
| `bookmarklet/bookmarklet.js` | "Check on OffsetMap" bookmarklet. On a Verra (`registry.verra.org/app/projectDetail/VCS/<n>`) or Gold Standard (`registry.goldstandard.org/projects/details/<n>`) project page it reads the project ID from the address bar and opens the OffsetMap lookup with that ID filled in. On any other page it opens the lookup empty. It reads the URL only, not the page. |
| `bookmarklet/bookmarklet.min.txt` | The same code as a one-line `javascript:` URL. Create a bookmark and paste this text as its address. |
| `sheets/README.md` | Google Sheets formulas (`IMPORTDATA`) that load the published Ledger CSV files into a sheet. |
| `python/retirements_by_registry.py` | Standard-library Python script. Downloads the monthly retirements CSV from the Ledger and prints credits retired per registry (Verra, Gold Standard, ACR, CAR), optionally for one year. |

Run the script:

```
python python/retirements_by_registry.py --year 2025
```

## Licence

- Code in this repository: MIT (see `LICENSE`).
- Data: the CSV files are published by the OffsetMap Ledger. The Ledger states "Charts and figures may be reused with a link to this page." Link to the Ledger page the file came from when you reuse it. The Ledger does not publish a separate Creative Commons licence for these CSV files, so none is granted here. The underlying records belong to their registries (Verra, Gold Standard, American Carbon Registry, Climate Action Reserve); see the Ledger methodology page.

## Ledger pages

- Registry ID lookup and developer notes: <https://offsetmap.com/blog/carbon-credit-developers/>
- Monthly retirements (source of the CSV above): <https://offsetmap.com/blog/carbon-credit-retirements-november-2026/>
- Carbon credit statistics (issued vs retired by registry): <https://offsetmap.com/blog/carbon-credit-statistics/>
- Unretired carbon credits: <https://offsetmap.com/blog/unretired-carbon-credits/>
- Retiring carbon credits: <https://offsetmap.com/blog/retiring-carbon-credits/>
- Methodology and corrections: <https://offsetmap.com/blog/methodology/>
- All Ledger articles: <https://offsetmap.com/blog/>

Published CSV files can be replaced when the Ledger revises a figure (<https://offsetmap.com/blog/data-revisions/>). The "November 2026" file name is fixed; a later article will carry newer months.
