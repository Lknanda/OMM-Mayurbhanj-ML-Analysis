import re
import pandas as pd

def flatten_columns(columns):
    """Flatten multi-row/MultiIndex Excel headers into stable strings."""
    flattened = []
    for col in columns:
        parts = col if isinstance(col, tuple) else (col,)
        cleaned = [str(x).strip() for x in parts if pd.notna(x) and str(x).strip() and not str(x).startswith("Unnamed")]
        name = "_".join(cleaned)
        name = re.sub(r"\s+", "_", name.lower())
        name = re.sub(r"[^a-z0-9_]+", "", name)
        flattened.append(name or "unnamed")
    return flattened

def standardise_text(series):
    return (series.astype("string").str.strip().str.replace(r"\s+", " ", regex=True))

def drop_total_rows(df):
    """Conservative helper: flags likely total rows; review before applying."""
    text = df.astype("string").fillna("")
    mask = text.apply(lambda col: col.str.fullmatch(r"\s*(grand\s+)?total\s*", case=False)).any(axis=1)
    return df.loc[~mask].copy(), df.loc[mask].copy()
