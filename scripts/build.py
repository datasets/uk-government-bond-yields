#!/usr/bin/env python3
"""Yields on UK government bonds (gilts) for every working day since 1982, from the Bank of England's database.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, io, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "gilt-yields.csv.gz"
live = "--offline" not in sys.argv
# Days when the source is plainly wrong: real yields and expected inflation all 0, and nominal curves far from both neighbours.
BAD = {"1996-09-27": ("real", "expected"), "2003-09-12": ("yield", "zero")}
B = "Yield from British Government Securities, {} year {}"
# column: (the Bank's series, its description, first day)
COLS = {}
for n, k, a, b in ((5, "S", "1993-12-01", "1985-01-02"), (10, "M", "1993-11-01", "1985-01-02"), (20, "L", "2000-01-04", "1996-06-03")):
    COLS[f"yield_{n}_year"] = (f"IUD{k}NPY", B.format(n, "Nominal Par Yield"), a)
    COLS[f"zero_coupon_yield_{n}_year"] = (f"IUD{k}NZC", B.format(n, "Nominal Zero Coupon"), "1992-02-11" if n == 20 else "1982-01-04")
    COLS[f"real_yield_{n}_year"] = (f"IUD{k}RZC", B.format(n, "Real Zero Coupon"), b)
    COLS[f"expected_inflation_{n}_year"] = (f"IUD{k}IZC", B.format(n, "Inflation Zero Coupon"), b)
COLS = {c: COLS[c] for c in sorted(COLS, key=lambda c: ["yield", "zero_coupon_yield", "real_yield", "expected_inflation"].index(re.sub(r"_\d+_year", "", c)))}
URL = "https://www.bankofengland.co.uk/boeapps/database/fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/1970&Dateto=now&SeriesCodes={}&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N"
def fetch(url):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read().decode("utf-8", "replace")
        except OSError as e:
            if i == 4 or 400 <= getattr(e, "code", 500) < 500: raise
            time.sleep(15 * (i + 1))
if live:
    table = {}
    for half in (list(COLS.values())[:6], list(COLS.values())[6:]):   # the Bank cuts the history short when asked for all twelve at once
        page = re.sub(r"\s+", " ", re.sub(r"<script.*?</script>", "", fetch(URL.format(",".join(s for s, _, _ in half))), flags=re.S))
        trs = re.findall(r"<tr[^>]*>(.*?)</tr>", page); plain = re.sub(r"<[^>]*>", " ", next((h for h in trs if "Yield from British" in h), ""))
        said = [(re.sub(r"\s+", " ", m[1]).strip(), m[2]) for m in re.finditer(r"(Yield from British.*?(?:Par Yield|Coupon))\s.*?(IUD\w{4})", plain)]
        assert said == [(t, s) for s, t, _ in half] and not re.search(r"(?i)discontinu|replaced by|revised", plain), ("columns changed", said)
        for r in trs:
            c = re.findall(r"<td[^>]*>\s*(.*?)\s*</td>", r)
            if not c or not re.fullmatch(r"\d\d \w{3} \d\d", c[0]): continue
            assert len(c) == 7, ("row cut", c)
            d = datetime.datetime.strptime(c[0], "%d %b %y").date(); d = d.replace(year=d.year - 100) if d > datetime.date.today() else d
            table.setdefault(d.isoformat(), {}).update({s: "" if v == "n/a" else v for (s, _, _), v in zip(half, c[1:])})
        time.sleep(3)
    s = io.StringIO(); w = csv.DictWriter(s, ["date", *(x for x, _, _ in COLS.values())], lineterminator="\n", restval=""); w.writeheader(); w.writerows({"date": d, **table[d]} for d in sorted(table)); RAW.write_bytes(gzip.compress(s.getvalue().encode(), 9, mtime=0))
raw = list(csv.DictReader(gzip.open(RAW, "rt"))); day = datetime.date.fromisoformat; rows, monthly, seen, stale = [], {}, set(), 0
KINDS = ("yield", "zero", "real", "expected")
assert raw[0]["date"] == "1982-01-04" and len(raw) >= 11365 and all(1 <= (day(b["date"]) - day(a["date"])).days <= 6 for a, b in zip(raw, raw[1:])), ("days missing", len(raw), raw[0]["date"])
if live: assert (datetime.date.today() - day(raw[-1]["date"])).days <= 24, ("source has stopped", raw[-1]["date"])
for r in raw:
    v = {"date": r["date"]}; drop = set(BAD.get(r["date"], ()))
    for k in KINDS:   # a whole curve that matches an earlier day to the fourth decimal is an old curve shown again
        now = (k, *(r[s] for c, (s, _, _) in COLS.items() if c.startswith(k)))
        if sum(map(bool, now)) > 2:
            if now in seen: drop.add(k); stale += 1
            seen.add(now)
    for c, (s, _, start) in COLS.items():
        x = r[s]
        assert x or r["date"] < start, ("hole", c, r["date"])
        if c.startswith(tuple(drop)): x = ""
        assert not x or -6 < float(x) < 20, ("implausible", c, r)
        v[c] = f"{float(x):.4f}" if x else ""
    gap = {k: abs(float(v[f"zero_coupon_yield_{k}_year"]) - float(v[f"real_yield_{k}_year"]) - float(v[f"expected_inflation_{k}_year"])) for k in (5, 10, 20) if v[f"real_yield_{k}_year"] and v[f"zero_coupon_yield_{k}_year"]}
    assert all(g < .3 for g in gap.values()), ("the Bank's curves disagree", v["date"], gap)
    assert not v["yield_10_year"] or not v["zero_coupon_yield_10_year"] or abs(float(v["yield_10_year"]) - float(v["zero_coupon_yield_10_year"])) < .5, ("the two 10-year yields are far apart", v)
    rows.append(v)
assert any(r["yield_10_year"] for r in rows[-4:]) and any(r["real_yield_10_year"] for r in rows[-4:]) and stale < 120, ("the source keeps showing old curves", stale)
for a, b in zip(rows, rows[1:]):
    for c in list(COLS)[:6]: assert not a[c] or not b[c] or abs(float(a[c]) - float(b[c])) < 1.6, ("jump", c, a, b)
for v in rows: monthly.setdefault(v["date"][:7] + "-01", []).append(v)
lastmonth = max(monthly); done = [m for m in sorted(monthly) if m != lastmonth]   # complete months only
means = [{"month": m, **{c: (f"{sum(xs) / len(xs):.3f}" if (xs := [float(v[c]) for v in monthly[m] if v[c]]) else "") for c in COLS}} for m in done]
for name, rs in (("daily", rows), ("monthly", means)):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h:
        w = csv.DictWriter(h, list(rs[0]), lineterminator="\n"); w.writeheader(); w.writerows(rs)
print(len(rows), "days to", rows[-1]["date"], stale, "old curves left out", "|", len(means), "months")
