The UK government's 10-year borrowing cost reached 5.43% on 8 October 2026, the highest since July 2007. In August 2020 it was 0.12%. This dataset has the yields on UK government bonds, known as gilts, for every working day, the longest since 1982.

## What stands out

- **Borrowing got dearer until October.** The 10-year yield was 4.5% at the start of 2026, passed 5% at the end of April, for the first time since July 2008, and was back at 5% on 17 December.
- **You can see the mini-budget of September 2022.** The 20-year yield went from 3.7% on 22 September, the day before it, to 4.7% on 27 September. The next day the Bank of England stepped in to buy bonds, and it fell by 0.66 points, the largest one-day move since 2000, when this series starts.
- **For a while the UK was paid to borrow.** The 5-year yield was below zero on about 125 days, all in 2020 and 2021.
- **Lenders earn more than inflation again.** The 10-year yield above retail price inflation was −3.4% on 7 December 2021 and 2.2% on 17 November 2026.

## Why it matters

A bond's yield is what a buyer earns a year by paying today's price and holding it until it is repaid. When bond prices fall, yields rise. Gilt yields set what the UK government pays on new debt, and they move closely with the market rates that lenders use to price fixed-rate mortgages.

## Data

- `data/daily.csv`: one row per working day.
- `data/monthly.csv`: averages by month.

Use `yield_10_year` for the figure closest to the news. Use `zero_coupon_yield_10_year` for a series that goes back to 1982.

## Caveats

- **These are calculated yields, not those of one traded bond.** The Bank of England fits a smooth curve to the prices of many gilts.
- **The two kinds of yield differ.** On 8 October 2026 the 10-year yield was 5.43% on one measure and 5.48% on the other, which had last been that high in February 2000.
- **"Above inflation" means the retail prices index (RPI)**, which has usually risen faster than the main consumer prices index (CPI). From February 2030 the RPI will be worked out the way the CPIH index is, so most of a 10-year or 20-year reading now rests on the new method.
- **Expected inflation is what bond prices imply.** It includes what investors pay for safety against inflation, so it is not a pure forecast.
- **Some days are left out.** On about 45 days the Bank's database shows an old curve again, and on two days it is plainly wrong. We left those values blank.
- **The Bank changed data suppliers.** Curves from 18 December 2026 rest on prices from LSEG and Tullett Prebon, not Bloomberg and Tradeweb. The Bank says the difference is small.
- **Usually published the next working day**, with a pause over Christmas. The zero-coupon yields are continuously compounded, the par yields are not.

## Source and licence

Contains Bank of England data, licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Bank of England Database, [Yields](https://www.bankofengland.co.uk/statistics/details/further-details-about-yields-data), figures to 17 December 2026, retrieved 26 December 2026; see the [Bank's terms](https://www.bankofengland.co.uk/legal). We put twelve series side by side, worked out monthly averages and left out faulty days and repeated curves.

See also [the UK 10-year yield by year and quarter](https://datahub.io/core/bond-yields-uk-10y), [German government bond yields](https://datahub.io/core/germany-government-bond-yields), [US Treasury yields](https://datahub.io/core/us-treasury-yield-curve), [Japanese government bond yields](https://datahub.io/core/japan-government-bond-yields) and [the Bank of England's interest rate](https://datahub.io/core/bank-of-england-interest-rate).

## Upkeep

Updated daily, Monday to Friday: a job fetches the Bank of England's figures and checks them before publishing. Figures quoted here and in the chart text are as of 17 December 2026.
