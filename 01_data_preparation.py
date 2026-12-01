"""Starter data preparation entry point.

Before running, place source workbooks in data/raw and edit config/config.yaml.
Then inspect each workbook's worksheets and map its actual column names.
"""
from pathlib import Path
import yaml
import pandas as pd
from omm_analysis.io_utils import read_excel_workbook, ensure_output_dirs
from omm_analysis.preprocessing import flatten_columns, drop_total_rows

ROOT = Path(__file__).resolve().parents[1]
with open(ROOT / "config/config.yaml", encoding="utf-8") as f:
    cfg = yaml.safe_load(f)

ensure_output_dirs(ROOT / cfg["outputs"]["root"])
raw = ROOT / cfg["data"]["raw_dir"]
sources = ["beneficiary_file", "ragi_file", "non_ragi_file", "rabi_file"]

for key in sources:
    path = raw / cfg["data"][key]
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Copy the authorised source workbook into data/raw "
            "and update config/config.yaml."
        )
    xls = pd.ExcelFile(path)
    print(f"\\n{key}: {path.name}; worksheets={xls.sheet_names}")
    for sheet in xls.sheet_names:
        df = pd.read_excel(path, sheet_name=sheet, header=None)
        print(f"  {sheet}: raw shape={df.shape}")

print("\\nInspection only: determine header rows and column mappings from workbook layouts.")
print("Do not flatten or remove rows until the correct header and total-row rules are verified.")
