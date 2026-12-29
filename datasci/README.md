# Data analysis starter

A pyflyby setup for data work. It changes nothing outside this folder.

## Setup

From the repository root, in a virtual environment:

```bash
pip install . -r datasci/requirements.txt
```

## Run the demo

```bash
cd datasci
./start.sh demo.ipy
```

This prints a weekly revenue table and writes `sales_chart.png`. The demo has
no import statements.

## Explore

```bash
./start.sh
```

Then use `sales_df`, `pd`, `np`, `plt`, `sns`, `px` or `pl` without importing
them. `sales_df` is read from `data/sales.csv` (synthetic data) on first use.

## Tests

From the repository root:

```bash
pip install "pytest>=9" pytest-xdist
pytest --confcutdir=datasci datasci
```

## What is here

| File | Purpose |
|---|---|
| `.pyflyby` | Import aliases, and shipped entries to ignore |
| `lazy_datasets.py` | Turns each CSV in `data/` into a lazy variable |
| `start.sh` | Starts IPython with both |
| `demo.ipy` | Example analysis and chart |
| `test_lazy_datasets.py` | Tests for the dataset extension |

## Your own data

Git ignores everything in `data/` except the sample file.

Put a CSV in `data/` and restart. Each file becomes its own variable, loaded on
first use. The names are listed at startup.

| File | Variable |
|---|---|
| `customers.csv` | `customers_df` |
| `web-traffic.csv` | `web_traffic_df` |
| `2025 orders.csv` | `data_2025_orders_df` |

Columns named `date` or ending in `_date` are parsed as dates where possible.
If two files would get the same name, the second is skipped with a message.

To use the import profile with `tidy-imports` on files elsewhere, run this from
the repository root:

```bash
export PYFLYBY_PATH="-:$PWD/datasci/.pyflyby"
```
