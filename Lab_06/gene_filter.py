#!/usr/bin/env python3
"""
Gene Table filtering with comprehensions using a CSV file
"""
import csv
import sys


def main(path):
    with open(path) as fh:
        rows = list(csv.DictReader(open(path)))
    """Go through the csv file and count, sort, name and average the lengths for GC bases """
    gc_rich = [r for r in rows if float(r['gc']) > 0.5]
    names_gc = sorted(r['gene'] for r in gc_rich)
    mean_gc = sum(int(r['length']) for r in gc_rich) / len(gc_rich)

    """Go through the csv file and count, sort, name and average the lengths for GC bases """


if __name__ == "__main__":
    main(sys.argv[1])
