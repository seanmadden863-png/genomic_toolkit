#!/usr/bin/env python3


"""
# LAB 05: this script WORKS but is messy. REFACTOR it into clean, type-hinted Python
# without changing what it prints:
#   - add type hints to the functions,
#   - use meaningful variable names,
#   - split the work into small, single-purpose functions,
#   - add a module docstring and a comment on the non-obvious line.
# A BED interval is 0-based half-open, so its length is (end - start).

--- AI-use disclosure -------------------------------------------------------
I used Google Gemini 3.6 on thinking mode

-----------------------------------------------------------------------------

"""

import sys

def interval_length(start: int, end: int) -> int:
    return end - start

def summarize(path: str) -> tuple[int, int]:
    interval_count = 0
    total_bp = 0

    with open(file_path) as file_path:
        for line in file:
            if line.strip()=='':
                continue
            p = line.split()
            interval_count += 1
            total_bp += interval_length(int(p[2])-int(p[1]))
        print('intervals: '+str(interval_count))
        print('total covered bp: '+str(total_bp))



def go(f):
    x=open(f); n=0; t=0
    for l in x:
        if l.strip()=='':continue
        p=l.split()
        n=n+1
        t=t+(int(p[2])-int(p[1]))
    print('intervals: '+str(n))
    print('total covered bp: '+str(t))


go(sys.argv[1])
