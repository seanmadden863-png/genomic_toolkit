#!/usr/bin/env python3
"""
Gene Table filtering with comprehensions using a CSV file

--- AI-use disclosure -------------------------------------------------------
I used Google Gemini 3.6 on thinking mode to help with the for loop part of the summarize function, and to check over the code to make sure I did not miss 
any easy to see fixes.

The prompts I used were: 
-----------------------------------------------------------------------------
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
    at_rich = [r for r in rows if float(r['gc']) < 0.5]
    names_at = sorted(r['gene'] for r in at_rich)
    mean_at = sum(int(r['length']) for r in at_rich) / len(at_rich)

            
    print(f"GC-rich genes: {', '.join(names_gc)}")
    print(f"mean length of GC-rich genes: {mean_gc:.2f}")
    print(f"AT-rich genes: {', '.join(names_at)}")
    print(f"mean length of AT-rich genes: {mean_at:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
