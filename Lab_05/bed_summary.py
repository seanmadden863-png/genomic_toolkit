#!/usr/bin/env python3


"""
Summary for interval coutns and total base pair counts using a BED file:

This script reads a BED file and counts the number of intervals and computes the total number of base pairs

--- AI-use disclosure -------------------------------------------------------

The prompts I used were: "Copy and pasted the old code" Hey Gemini I attached some code that I want to change to more readable code usign type hints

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
