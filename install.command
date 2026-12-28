#!/bin/sh
cd -P "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3.9+ required. See README for manual installation." >&2
    exit 1
fi
exec python3 -B tools/manage.py install --with-rules
