# 🇱🇰 Sri Lanka Economic Outlook 2026

An independent research project using official statistics and Python to look at Sri Lanka’s economic recovery and household welfare.

## What I’m looking at

- Quarterly GDP growth and NCPI inflation
- The relationship between growth and inflation
- Changes in household income, expenditure and poverty
- Differences between urban, rural and estate households
- Whether macroeconomic recovery is reflected in household welfare

## A few findings

- Average quarterly GDP growth during 2025 Q1–2026 Q2 was about **4.84%**.
- Average year-on-year NCPI inflation over the same period was about **1.42%**.
- Preliminary 2025 Q1 estimates put real mean household income about **32.8% below** 2019 and real median income about **39.3% below**.
- The preliminary national poverty headcount was **16.0%**; the estate-sector estimate was **23.0%**.

These are descriptive findings, not causal estimates. The 2025 household figures cover January–March only and are preliminary.

## Charts

### GDP growth and inflation

![Sri Lanka GDP growth and inflation chart](notebooks/macro_recovery_gdp_inflation_2026.png)

### Household welfare

![Sri Lanka household welfare dashboard](notebooks/household_welfare_dashboard_2026.png)

## Project files

- `data/curated/` — curated datasets
- `metadata/` — source register and data dictionary
- `notebooks/` — analysis notebooks and charts
- `scripts/` — data validation utility

## Run the notebooks

Install the dependencies and start Jupyter:

```bash
pip install -r requirements.txt
jupyter notebook
```

Check `metadata/source_register.csv` and `metadata/DATA_DICTIONARY.md` for sources and definitions before using the data.

## Notes on the analysis

- The 2025 HIES figures are preliminary first-quarter estimates, not full-year results.
- Real household income and expenditure are expressed in 2016 prices.
- Survey timing and methods can affect comparisons across years.
- GDP and inflation correlations are exploratory and do not show cause and effect.
- This is independent research, not an official government forecast.

Further work may cover labour markets, external trade and public finance.
