# Registers datasets that load the first time you use their name.
# Run by start.sh; needs the pyflyby IPython extension.
from pathlib import Path

from pyflyby import add_import

_data = Path(__file__).resolve().parent / "data"

# To add a dataset, copy this block and change the name and file.
add_import("sales_df", f"""
    import pandas as pd
    sales_df = pd.read_csv({str(_data / "sales.csv")!r}, parse_dates=["date"])
""")

del Path, add_import, _data
