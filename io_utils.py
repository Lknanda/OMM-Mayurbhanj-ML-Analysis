from pathlib import Path
import pandas as pd

def read_excel_workbook(path, sheet_name=0, **kwargs):
    """Read one worksheet; preserve original workbook separately."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Workbook not found: {path}")
    return pd.read_excel(path, sheet_name=sheet_name, **kwargs)

def ensure_output_dirs(root="outputs"):
    root = Path(root)
    for name in ["figures", "tables", "metrics", "predictions"]:
        (root / name).mkdir(parents=True, exist_ok=True)
    return root
