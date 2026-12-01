"""Master workflow launcher.

This starter intentionally runs the environment and workbook-inspection stages only.
Later stages require source-specific column mappings and verified analytical targets.
"""
import subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for script in ["00_check_environment.py", "01_data_preparation.py"]:
    subprocess.run([sys.executable, str(root / "scripts" / script)], cwd=root, check=True)
print("Starter inspection workflow completed. Complete mappings before analysis.")
