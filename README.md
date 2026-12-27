# Verra VCS project lookup bookmarklet (and other carbon credit snippets)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25175483.svg)](https://doi.org/10.5281/zenodo.25175483)

One click on a Verra (VCS) or Gold Standard project page opens that project in the free OffsetMap lookup. Create a bookmark and paste this line as its address:

```
javascript:%28function%28%29%7Bvar%20h%3Dlocation.hostname%2Cp%3Dlocation.pathname%2Cm%3Dh%3D%3D%3D%27registry.verra.org%27%3F%2F%5C%2FprojectDetail%5C%2FVCS%5C%2F%28%5Cd%2B%29%2F.exec%28p%29%3Ah%3D%3D%3D%27registry.goldstandard.org%27%3F%2F%5C%2Fprojects%5C%2Fdetails%5C%2F%28%3F%3AGS%29%3F%28%5Cd%2B%29%2Fi.exec%28p%29%3Anull%2Cid%3Dm%3F%28h%3D%3D%3D%27registry.verra.org%27%3F%27VCS%27%3A%27GS%27%29%2Bm%5B1%5D%3A%27%27%3Bwindow.open%28%27https%3A%2F%2Foffsetmap.com%2Fblog%2Fcarbon-credit-developers%2F%27%2B%28id%3F%27%3Fid%3D%27%2Bid%3A%27%27%29%2B%27%23id-lookup-q%27%29%7D%29%28%29
```

It reads the project ID from the address bar only, never the page. Try the lookup directly: <https://offsetmap.com/tools/carbon-credit-project-lookup?src=github>

## About this repository

Small, copy-paste tools for checking carbon credit projects and reading public carbon credit retirement data. They use the public registry numbers OffsetMap publishes; nothing here needs an account or an API key.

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
- Monthly retirements, November 2026 article: <https://offsetmap.com/blog/carbon-credit-retirements-november-2026/>
- Carbon credit statistics (issued vs retired by registry): <https://offsetmap.com/blog/carbon-credit-statistics/>
- Unretired carbon credits: <https://offsetmap.com/blog/unretired-carbon-credits/>
- Retiring carbon credits: <https://offsetmap.com/blog/retiring-carbon-credits/>
- Methodology and corrections: <https://offsetmap.com/blog/methodology/>
- All Ledger articles: <https://offsetmap.com/blog/>

Published CSV files can be replaced when the Ledger revises a figure (<https://offsetmap.com/blog/data-revisions/>). The monthly retirements file (<https://offsetmap.com/blog/data/retirements-monthly.csv>) keeps its address and gets a new row each month.
