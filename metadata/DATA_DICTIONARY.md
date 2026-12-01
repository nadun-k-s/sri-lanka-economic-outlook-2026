# Data dictionary and caveats

## household_indicators.csv
Survey-period household-level indicators. Values for 2019 are full-year HIES. 2025-Q1 rows are preliminary January-March 2025 results and must not be presented as full-year HIES results.

## ncpi_monthly_index_extract.csv
Monthly headline NCPI index (2021=100), transcribed from the DCS published movements table for Jan 2022-Apr 2026. It is an extracted table, not household microdata. Verify the latest DCS workbook/release before final publication.

## latest_macro_snapshots.csv
Latest selected macroeconomic observations displayed on DCS pages at the time this resource pack was assembled. Different indicators have different reference periods. Do not merge into a monthly time series without respecting frequency and definition.

## infographic_claims_separate.csv
Values visible in the user-provided infographic. 2019 medians match DCS HIES. 2025 medians and the 2026 expenditure estimate are retained as claims for audit and are NOT independently verified here. Do not use these as confirmed model targets until verified against the revised HIES 2025 bulletin.

## Statistical cautions
- A difference between separately estimated median income and median expenditure is not the median household's observed savings/deficit.
- Do not compare CCPI and NCPI index levels as if they were one series.
- Do not splice NCPI and CCPI series.
- Do not extrapolate a single Jan-Mar 2025 preliminary HIES period as a full-year survey without a clear caveat.
- The poverty line is a per-person monthly threshold, not household expenditure.
- Treat 2026 values as actual only when the official source has published the relevant period.
