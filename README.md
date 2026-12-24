# Zambia insurance data

Zambia's life and non-life insurance market, from the reports of the Pensions and Insurance Authority (PIA). Part of a set of country repositories that share one structure with the Kenya data.

**Explorer:** https://claude.ai/artifact/N2TGo62sk7RR5eWZbUawJv

**Country profile:** [COUNTRY_PROFILE.md](COUNTRY_PROFILE.md) has the main indicators, premium by class and every insurer's premium for the latest two years, in local currency and US dollars. The explorer's Country profile page shows the same for every year, and `data/processed/country_profile.csv` holds the table. Rebuild with `python tools/country_profile.py`.

**Registered companies:** the explorer lists insurers and reinsurers by year on one page, and brokers and other licensed firms on another, one type at a time. `reference/register.csv` holds the names as printed, with the source; `reference/register_counts.csv` holds the numbers the regulator (or insurers' federation) published; `data/processed/register.csv` is the joined table. `reference/register_aliases.csv` holds the names joined by hand (renames and spellings); correct it there if a link is wrong. The `basis` column says where a name comes from: `register` is a printed list for that year, `filings` or `returns` means the insurer reported figures for the year (used when no list is available, so a licensed company that did not report is missing), and `licence_date` means the year was worked out from the licence date on a later list (so companies that have since closed are missing). Individual agents are counted, not named. Rebuild with `python tools/register.py`.

**Filled gaps (asterisk):** for a year with no published list of a type of company, a company is added when it is on both the last list before the gap and the first list after it. These rows have the basis `filled` and carry an asterisk in the explorer. Gaps longer than two years are left empty; the limit is in `reference/register_options.csv`. A firm that joined or left inside the gap is missing, so the filled number is a minimum. An insurer left off a published list is also added if it reported figures for that year and is in the data before and after. Filled rows are never used to work out who joined or left. Used for 2022 and 2023, and for loss adjusters and claims agents in 2025.

## What is here

PIA's annual reports hold market income statements and balance sheets for general and long-term insurance, and pie charts of insurers' market shares and of premium by class. The quarterly insurance reports continue the same figures, unaudited, to September 2026.

1,086 values on standard lines, 39 insurers, 2013 to 2026.

| File | What it is |
|---|---|
| `reference/figures.csv` | Every figure taken from the reports, with file, page and table |
| `data/processed/life_consolidated.xlsx` | Everything for Excel |
| `data/processed/life_annual_by_company.csv` | Per insurer, year and line: premium, claims, ratios, share, rank |
| `data/processed/life_market_by_line.csv` | The market per year and line |
| `data/processed/life_standard.csv.gz` | Every value on standard lines, in local currency and US$ |
| `data/raw/` | The source reports, with links and checksums in `manifest.csv` |
| `validation/` | Checks and coverage |

File names keep the `life_` prefix used in the Kenya repository; the `line` column gives the segment (`nl_` = non-life).

## Read this before using the data

- Source: PIA's annual reports (2013 to 2017, 2019 to 2023 and 2025) and quarterly insurance reports (Q4 2024, Q4 2025, Q3 2026). The 2018 and 2024 annual reports were too large to download; 2018 comes from the 2019 report and 2024 from the Q4 2025 report.
- PIA does not publish insurers' accounts. It prints market shares in pie charts, which were read by eye. Insurer premium here is share x market premium. In 2014, 2016 (life), 2017 (life), 2019, 2021, 2022, 2025 and 2026 shares are printed to a whole percent, so a small insurer's premium can be out by half or more.
- Insurers with a printed share of 0%, and those grouped as 'Others' from 2024, have no figure. There are no insurer shares for 2018.
- PIA does not split claims by insurer or, except in 2016, by class, and never separates group life. A group risk loss ratio cannot be worked out.
- The life claims figure is net benefits and claims of all kinds, including health, maturities and surrenders.
- IFRS 17: from 2024 the audited statements are on a new basis. The ratios here stay on the old premium basis by using the unaudited quarterly reports for 2024 and later. Audited insurance revenue is added as separate measures for 2024 and 2025 (life profit for those years is also from the audited statement); the 2025 classes are shares of that revenue.
- The Q4 2025 report gives general premium of K6,839m; the 2025 annual report gives K6,900m. For life the two are K3,618m and K3,657m.
- Classes other than 2016 are printed percentages of the market x market premium. 2023 general percentages add to 99.
- 2013 profit for life was restated in the 2014 report, and the restated figures are used. 2019 life profit is as restated in the 2020 report.
- Quarters are year to date: Q3 2026 is January to September.
- The switch from Metropolitan Life to One Life is inferred from the order of the charts and needs confirming.

## Checks

| Check | Pass |
|---|---|
| Classes add up to the insurer's or market's total | 14 of 15 |

The one total that misses is PIA's own rounding: the 2023 general class percentages add to 99.

## Rebuild

```bash
pip install -r requirements.txt
python tools/build_figures.py   # reads data/raw into reference/figures.csv (needs poppler-utils)
./run_all.sh                    # figures.csv to all outputs
python -m pytest -q tests
```

To add a report: put it in `data/raw/`, add its tables to `tools/build_figures.py`, and run the three commands. Figures are the regulator's; check them against the source page before relying on one.
