from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
for rel in [
    "data/curated/household_indicators.csv",
    "data/curated/ncpi_monthly_index_extract.csv",
    "data/curated/latest_macro_snapshots.csv",
    "data/curated/infographic_claims_separate.csv",
]:
    p = ROOT / rel
    df = pd.read_csv(p)
    print(f"{rel}: {len(df)} rows; {len(df.columns)} columns")
    assert len(df) > 0

h = pd.read_csv(ROOT / "data/curated/household_indicators.csv")
assert ((h["period"] == "2019") & (h["indicator"] == "median_household_income_monthly") & (h["value"] == 53333)).any()
print("Basic validation passed.")
