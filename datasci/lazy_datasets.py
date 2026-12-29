"""
Register each CSV in data/ as a dataset that loads on first use.

An IPython extension, loaded by start.sh after the pyflyby extension.
"""

from   pathlib                  import Path
import re

from   pyflyby                  import add_import

DATA_DIR = Path(__file__).resolve().parent / "data"

# Source of the module that pyflyby runs the first time a dataset is used.
# Columns named "date" or "..._date" are parsed as dates when possible.
LOADER_TEMPLATE = """\
import pandas as pd

{name} = pd.read_csv({path!r})
for column in {name}.columns:
    if column.lower() == "date" or column.lower().endswith("_date"):
        try:
            {name}[column] = pd.to_datetime({name}[column])
        except (ValueError, TypeError):
            pass
"""


def variable_name(stem: str) -> str:
    """
    Turn a file name stem into a variable name.

    For example, "web-traffic" becomes "web_traffic_df" and "2025 orders"
    becomes "data_2025_orders_df".
    """
    name = (re.sub(r"\W+", "_", stem).strip("_") or "data") + "_df"
    return name if name.isidentifier() else "data_" + name


def register_datasets(data_dir: Path) -> None:
    """Register every CSV in ``data_dir`` and print the variable names."""
    registered: dict[str, str] = {}
    for path in sorted(data_dir.glob("*")):
        if path.suffix.lower() != ".csv" or not path.is_file():
            continue
        name = variable_name(path.stem)
        if not name.isidentifier():
            print(f"Skipped {path.name}: cannot make a variable name from it")
        elif name in registered:
            other = registered[name]
            print(f"Skipped {path.name}: {name} is taken by {other}")
        else:
            add_import(name, LOADER_TEMPLATE.format(name=name, path=str(path)))
            registered[name] = path.name

    if registered:
        print("Datasets:", ", ".join(registered))


def load_ipython_extension(ipython) -> None:
    """Called by IPython when the extension is loaded."""
    register_datasets(DATA_DIR)
