#!/bin/sh
# Start IPython with the data profile and lazy datasets.
here=$(cd "$(dirname "$0")" && pwd)
# "-" keeps pyflyby's default import database.
# PYTHONPATH lets IPython find the lazy_datasets extension.
PYTHONPATH="$here${PYTHONPATH:+:$PYTHONPATH}" PYFLYBY_PATH="-:$here/.pyflyby" \
    exec ipython --ext=pyflyby --ext=lazy_datasets "$@"
