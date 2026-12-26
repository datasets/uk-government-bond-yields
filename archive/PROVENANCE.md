# Provenance

`gilt-yields.csv.gz` (sha256 05624b39d49e596d9f33f5e1c875ca0f2a9e0a76333693d0ccbd7bf50923b6b2): twelve daily series from the Bank of England's database, from the page https://www.bankofengland.co.uk/boeapps/database/fromshowcolumns.asp (the full addresses are in `scripts/build.py`), one row per day, values as shown there. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence (https://www.bankofengland.co.uk/legal, "Bank of England Database"): "Reproduction of data in the Database is subject to the terms of the UK Open Government Licence, allowing and encouraging free and flexible data reuse." The Bank's yield curve spreadsheets are not part of the Database and are not used here.

Changes made: yields above inflation and expected inflation left blank on two days when the source is plainly wrong: 27 September 1996 (all zero) and 28 November 2022 (real yields more than a point away from the days around them, and from the Bank's own other two curves). Monthly averages worked out. No other figure altered.
