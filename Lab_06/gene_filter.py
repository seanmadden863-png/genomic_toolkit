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
    # TODO: names = sorted list of the "gene" values in gc_rich   (a comprehension)
    names = sorted(r['gene']for r in gc_rich)
    # TODO: mean_len = mean of int(row["length"]) over gc_rich
    mean_len = sum(int(r['length']) for r in gc_rich) / len(gc_rich)
    print(f"GC-rich genes: {', '.join(names)}")
    print(f"mean length of GC-rich genes: {mean_len:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
