# 🇱🇰 Sri Lanka Economic Outlook 2026

I’m using official statistics and Python notebooks to look at Sri Lanka’s recovery and how it compares with household incomes, spending and poverty.

The main question I’m exploring is: **Has the macroeconomic recovery reached households?**

## What I’ve analysed

**Macroeconomic performance:** quarterly GDP growth, NCPI inflation, and their relationship, including a sensitivity check for high-inflation quarters.

**Household welfare:** real income and expenditure, poverty trends, and differences between urban, rural and estate households.

## Findings so far

### Growth and inflation

From 2025 Q1 to 2026 Q2, average quarterly GDP growth was **4.84%**. The average of quarterly mean year-on-year NCPI inflation was **1.42%** over the same six quarters.

That average doesn’t describe the latest price movement: the latest NCPI release in this project is for October 2026, when year-on-year inflation was **8.5%**. The macro chart currently runs through 2026 Q2. [DCS NCPI release](https://www.statistics.gov.lk/WebReleases/NCPI_Oct_2026)

In the 14 matched quarters from 2023 Q1 to 2026 Q2, GDP growth and inflation had a Pearson correlation of **-0.977**. When the two quarters with inflation above 10% are excluded, it falls to **-0.294**. This is an exploratory result from a small sample; it does not show that one measure causes the other.

### Household income and spending

Comparing the 2019 HIES with preliminary HIES estimates for January–March 2025, the real figures in the project show:

| Measure | Change in real terms |
|---|---:|
| Mean household income | **-32.8%** |
| Median household income | **-39.3%** |
| Mean household expenditure | **-21.4%** |
| Median household expenditure | **-15.5%** |

The real values are expressed in 2016 prices. The 2025 figures are preliminary and cover only the first three months of the survey. [DCS HIES publications](https://www.statistics.gov.lk/IncomeAndExpenditure/)

### Differences between residential sectors

Preliminary HIES 2025 Q1 estimates show different income, spending and poverty levels across sectors.

| Sector | Mean monthly income | Mean monthly expenditure | Difference between means | Poverty rate |
|---|---:|---:|---:|---:|
| Urban | Rs. 178,455 | Rs. 158,023 | +Rs. 20,432 | 7.8% |
| Rural | Rs. 110,613 | Rs. 108,918 | +Rs. 1,695 | 17.3% |
| Estate | Rs. 72,558 | Rs. 88,691 | -Rs. 16,133 | 23.0% |
| Sri Lanka | Rs. 120,266 | Rs. 116,191 | +Rs. 4,075 | 16.0% |

These are differences between group averages. They do not tell us whether individual households saved or borrowed. The urban and estate poverty estimates also have higher sampling variability than the rural estimate.

The national poverty headcount was **22.5% in 2012/13**, **16.0% in 2016**, **14.3% in 2019**, and **16.0% in the preliminary 2025 Q1 results**. The latest figure is preliminary, rather than a full-year estimate.

## Charts

### GDP growth and inflation

![Quarterly GDP growth and NCPI inflation](notebooks/macro_recovery_gdp_inflation_2026.png)

### Household welfare

![Real household welfare changes and sector comparisons](notebooks/household_welfare_dashboard_2026.png)

### Income, expenditure and poverty by sector

![Household income-expenditure gap and poverty by sector](notebooks/household_financial_pressure_refined_2026.png)

## Run the notebooks

```bash
pip install -r requirements.txt
jupyter notebook
```

The notebooks and chart files are in `notebooks/`. The curated data is in `data/curated/`. For sources, definitions and data notes, see [`metadata/source_register.csv`](metadata/source_register.csv) and [`metadata/DATA_DICTIONARY.md`](metadata/DATA_DICTIONARY.md).

## A few limits to keep in mind

- HIES is generally collected over 12 months to account for seasonal changes. A first-quarter estimate and a full-year survey are not perfectly comparable.
- The GDP-inflation analysis has only 14 matched quarterly observations; the 2022 year-on-year inflation observations are unavailable in the current series.
- Correlation describes an association, not cause and effect.
- This is independent research, not an official government forecast.

I plan to extend the analysis to employment, the external sector and public finance.

## 📚 Data and sources

The analysis is based mainly on publications from Sri Lanka’s Department of Census and Statistics (DCS).

| Topic | Source |
|---|---|
| GDP growth | [DCS National Accounts](https://www.statistics.gov.lk/NationalAccounts/StaticalInformation/GDP2015_expand) — quarterly estimates and time series (2015 base) |
| NCPI | [Monthly NCPI releases](https://www.statistics.gov.lk/InflationAndPrices/StaticalInformation/MonthlyNCPI) and [NCPI movements](https://www.statistics.gov.lk/Resource/en/InflationAndPrices/NCPI/MovementsOf-NCPI.pdf) — index base 2021=100 |
| NCPI methods | [DCS technical note](https://www.statistics.gov.lk/Resource/en/InflationAndPrices/NCPI/NCPITecnicalNote.pdf) |
| Household income and expenditure | [DCS HIES publications](https://www.statistics.gov.lk/IncomeAndExpenditure/) — revised preliminary 2025 results and the 2019 final results |
| Historical household indicators | [DCS Statistical Data Sheet 2025](https://www.statistics.gov.lk/statistical_datasheet/datasheet-2025/english) |
| Poverty and poverty lines | [DCS poverty statistics](https://www.statistics.gov.lk/Poverty/staticalinformation) and [district poverty lines](https://www.statistics.gov.lk/povertyLine/2021_Rebase) |

### Project files

- [`data/curated/`](data/curated/) contains the datasets used in the analysis.
- [`notebooks/`](notebooks/) contains the analysis notebooks and chart files.
- [`metadata/source_register.csv`](metadata/source_register.csv) lists source links and provenance.
- [`metadata/DATA_DICTIONARY.md`](metadata/DATA_DICTIONARY.md) describes the fields and data caveats.

The 2025 HIES figures used here cover January–March and are preliminary. Check the publication period, definitions and any revisions when comparing them with other survey years.

\* I occasionally used ChatGPT to help find datasets, plan analyses, and troubleshoot during development.
