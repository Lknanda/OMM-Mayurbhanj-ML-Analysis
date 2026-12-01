import sys
from pathlib import Path
import pandas, numpy, scipy, sklearn, matplotlib, seaborn

print("Python:", sys.version)
for module in [pandas, numpy, scipy, sklearn, matplotlib, seaborn]:
    print(module.__name__, module.__version__)
for folder in ["data/raw", "data/processed", "outputs/figures",
               "outputs/tables", "outputs/metrics", "outputs/predictions"]:
    Path(folder).mkdir(parents=True, exist_ok=True)
print("Environment check completed.")
