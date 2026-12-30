from pathlib import Path
import pandas as pd


def load_trends_csv(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path, skiprows=1)
    date_col = df.columns[0]
    df = df.rename(columns={date_col: "date"})
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)

    for col in df.columns[1:]:
        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
            .str.replace("<1", "0.5", regex=False)
            .pipe(pd.to_numeric, errors="coerce")
        )
    return df