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
I used Google Gemini 3.6 on thinking mode to help with the for loop part of the summarize function

The prompts I used were: "Copy and pasted the old code" Hey Gemini I attached some code that I want to change to more readable code usign type hints
what would I change the variable names to that would make sense?

-----------------------------------------------------------------------------

"""

import sys

def interval_length(start: int, end: int) -> int:
    return end - start

def summarize(path: str) -> tuple[int, int]:
    interval_count = 0
    total_bp = 0

    with open(path) as file:
        for line in file:
            if line.strip()=='':
                continue
            p = line.split()
            interval_count += 1
            total_bp += interval_length(int(p[1]), int(p[2]))
    print('intervals: '+str(interval_count))
    print('total covered bp: '+str(total_bp))
    return interval_count, total_bp




summarize(sys.argv[1])
