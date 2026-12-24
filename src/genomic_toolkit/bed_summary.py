#!/usr/bin/env python3


"""
Summary for interval counts and total base pair counts using a BED file:

This script reads a BED file and counts the number of intervals and computes the total number of base pairs

--- AI-use disclosure -------------------------------------------------------
I used Google Gemini 3.6 on thinking mode to help with the for loop part of the summarize function, and to check over the code to make sure I did not miss 
any easy to see fixes.

The prompts I used were: "Copy and pasted the old code" Hey Gemini I attached some code that I want to change to more readable code usign type hints
what would I change the variable names to that would make sense? and "Hey gemini this is the finished project I have for the code from ealrier, what needs to be fixed and 
does this run the same as "Copy and pasted old code"

-----------------------------------------------------------------------------

"""

import sys

def interval_length(start: int, end: int) -> int:
    """Calculate the length of a single genomic interval."""
    return end - start          # BED intervals use 0-based half-open indexing, so length is end - start

def summarize(path: str) -> tuple[int, int]:
    """Go through BED file and compute total interval count and base pairs."""
    interval_count = 0
    total_bp = 0
    with open(path) as file:
        for line in file:
            if line.strip()=='':
                continue
            parts = line.split()
            interval_count += 1
            total_bp += interval_length(int(parts[1]), int(parts[2]))
    return interval_count, total_bp

def main():
    """Display summary output"""
    interval_count, total_bp = summarize(sys.argv[1])
    print('intervals: '+str(interval_count))
    print('total covered bp: '+str(total_bp))

if __name__ == "__main__":            
    main()


