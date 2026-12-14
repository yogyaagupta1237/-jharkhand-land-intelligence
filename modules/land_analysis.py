import pandas as pd

AREA_COLUMNS = [
    "agricultural_acres",
    "forest_acres",
    "barren_acres",
    "residential_acres",
    "water_acres",
    "other_acres",
]

def load_village_data(csv_path: str) -> pd.DataFrame:
    """Load the village dataset and validate required columns."""
    df = pd.read_csv(csv_path)
    required = ["district", "block", "village", "verification_status", *AREA_COLUMNS]
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    for column in AREA_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="coerce")
        if df[column].isna().any() or (df[column] < 0).any():
            raise ValueError(f"{column} must contain non-negative numeric values.")

    df["total_recorded_acres"] = df[AREA_COLUMNS].sum(axis=1)
    return df

def add_land_percentages(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with land-use percentages for each village."""
    result = df.copy()
    total = result["total_recorded_acres"].replace(0, pd.NA)
    for column in AREA_COLUMNS:
        label = column.replace("_acres", "")
        result[f"{label}_percent"] = (result[column] / total * 100).fillna(0).round(2)
    return result

def district_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize recorded land areas by district."""
    summary = df.groupby("district", as_index=False)[AREA_COLUMNS + ["total_recorded_acres"]].sum()
    return summary
