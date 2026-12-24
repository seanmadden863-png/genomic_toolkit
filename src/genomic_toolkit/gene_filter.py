#!/usr/bin/env python3
"""
Gene Table filtering with comprehensions using a CSV file

--- AI-use disclosure -------------------------------------------------------
I used Google Gemini 3.6 on thinking mode to help with the checking over to see if the code fit the rubric and to check the code

The prompts I used were: "Hey gemini can you check this code with the rubric that I attached below and let me know if there is anything to be fixed or improved"
-----------------------------------------------------------------------------
"""
import csv
import sys


def read_csv(path):
    with open(path) as fh:
        return list(csv.DictReader(open(path)))
def filter_gc(rows):
    return [r for r in rows if float(r['gc']) > 0.5]

def filter_at(rows):
    return [r for r in rows if float(r['gc']) < 0.5]

def name_sort_gc(rows):
    return sorted(r['gene'] for r in rows)

def name_sort_at(rows):
    return sorted(r['gene'] for r in rows)

def mean_length_gc(rows):
    return sum(int(r['length']) for r in rows) / len(rows)

def mean_length_at(rows):
    return sum(int(r['length']) for r in rows) / len(rows)

def results(names_gc, mean_gc, names_at, mean_at):
    print(f"GC-rich genes: {', '.join(names_gc)}")
    print(f"mean length of GC-rich genes: {mean_gc:.2f}")
    print(f"AT-rich genes: {', '.join(names_at)}")
    print(f"mean length of AT-rich genes: {mean_at:.2f}")



def main(path):
    """Filter gene table data for GC and AT content and display summary statistics."""
    rows = read_csv(path)

    gc_rich = filter_gc(rows)
    name_gc = name_sort_gc(gc_rich)
    mean_gc = mean_length_gc(gc_rich)

    at_rich = filter_at(rows)
    name_at = name_sort_at(at_rich)
    mean_at = mean_length_at(at_rich)

    results(name_gc, mean_gc, name_at, mean_at)



if __name__ == "__main__":
    main(sys.argv[1])
