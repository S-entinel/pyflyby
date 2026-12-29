#!/bin/sh
# Start IPython with the data profile and lazy datasets.
here=$(cd "$(dirname "$0")" && pwd)
# "-" keeps pyflyby's default import database.
PYFLYBY_PATH="-:$here/.pyflyby" exec ipython --ext=pyflyby \
    --InteractiveShellApp.exec_files="$here/startup.py" "$@"
