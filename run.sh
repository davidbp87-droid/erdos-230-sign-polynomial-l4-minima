#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O2 -o /tmp/erdos_run_bin code/*.c
nice -n 10 /tmp/erdos_run_bin > data/table.regenerated.txt
diff data/table.txt data/table.regenerated.txt && echo "TABLE REGENERATED IDENTICAL"
nice -n 10 python3 code/verify.py
