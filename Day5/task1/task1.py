import numpy as np
import pandas as pd

def clean_dataset(input_path: str = "raw_data.csv", output_path: str = "clean_data.csv") -> pd.DataFrame:
    df = pd.read_csv(input_path)

    before_rows = len(df)
    before_missing = int(df.isna().sum().sum())
    before_dupes = int(df.duplicated().sum())

    lower_cols = []
    title_cols = ["Education", "EnvironmentSatisfaction", "JobInvolvement","JobLevel", "Attrition", "BusinessTravel", "Department", "EducationField", "Gender", "JobRole" ]
    trim_only_cols = []
    date_cols = []
    numeric_cols = [
        "Age",
        "DailyRate",
        "DistanceFromHome",
        "HourlyRate",
    ]
    category_cols = ["Education", "EnvironmentSatisfaction", "JobInvolvement","JobLevel", "Attrition", "BusinessTravel", "Department", "EducationField", "Gender", "JobRole"]
    critical_cols = []
    flag_cols = []
    outlier_action = "keep"  # "cap", "drop", or "keep"

    for col in df.select_dtypes(include=["object", "string"]).columns:
        s = df[col].astype("string").str.strip()
        s = s.replace({"": pd.NA, "nan": pd.NA, "None": pd.NA, "NULL": pd.NA, "null": pd.NA})
        if col in lower_cols:
            s = s.str.lower()
        elif col not in trim_only_cols:
            s = s.str.title()
        df[col] = s

    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    for col in numeric_cols:
        if col in df.columns:
            cleaned = df[col].astype("string").str.replace(r"[$₹€£,\s]", "", regex=True)
            df[col] = pd.to_numeric(cleaned, errors="coerce")

    for col in category_cols:
        if col in df.columns:
            df[col] = df[col].astype("category")

    df = df.drop_duplicates().reset_index(drop=True)

    if critical_cols:
        df = df.dropna(subset=[c for c in critical_cols if c in df.columns])

    for col in flag_cols:
        if col in df.columns:
            df[f"{col}_is_missing"] = df[col].isna().astype(int)

    for col in numeric_cols:
        if col in df.columns and df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    for col in category_cols:
        if col in df.columns and df[col].isna().any():
            mode_val = df[col].mode(dropna=True)
            if not mode_val.empty:
                val = mode_val.iloc[0]
                if isinstance(df[col].dtype, pd.CategoricalDtype) and val not in df[col].cat.categories:
                    df[col] = df[col].cat.add_categories([val])
                df[col] = df[col].fillna(val)

    for col in df.select_dtypes(include=[np.number]).columns:
        if col.endswith("_is_missing"):
            continue
        q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
        iqr = q3 - q1
        if pd.isna(iqr) or iqr == 0:
            continue
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        mask = (df[col] < low) | (df[col] > high)
        if mask.any():
            if outlier_action == "cap":
                df[col] = df[col].clip(lower=low, upper=high)
            elif outlier_action == "drop":
                df = df[~mask]

    df = df.reset_index(drop=True)

    after_rows = len(df)
    after_missing = int(df.isna().sum().sum())
    after_dupes = int(df.duplicated().sum())

    summary = pd.DataFrame({
        "Metric": ["Rows", "Missing values", "Duplicates"],
        "Before": [before_rows, before_missing, before_dupes],
        "After": [after_rows, after_missing, after_dupes],
    })
    print(summary.to_string(index=False))
    print(
        f"Rows {before_rows} -> {after_rows} | "
        f"Missing values {before_missing} -> {after_missing} | "
        f"Duplicates {before_dupes} -> {after_dupes}"
    )

    print("\n--- Cleaning Decisions ---")
    print("Missing values: Checked per column; numeric -> median, categorical -> mode.")
    print("Data types & text: Stripped spaces, title-cased text cols, set category & numeric dtypes.")
    print("Duplicates: Removed exact duplicate rows.")
    print(f"Outliers (IQR): '{outlier_action}' chosen to preserve valid HR values/scale.")

    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    clean_dataset(r"Day4\task4\hr_attrition.csv", "clean_data.csv")