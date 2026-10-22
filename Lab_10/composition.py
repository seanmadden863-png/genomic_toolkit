#!/usr/bin/env python3
"""Nucleotide composition across all sequences in a FASTA, using NumPy.
Complete each TODO. Run: python3 composition.py data/sequences.fasta


--- AI-use disclosure -------------------------------------------------------
I used Google Gemini 3.6 on thinking mode to help with checking over my code and to help write the docstrings

The prompts I used were: "Hey gemini here is some code I wrote for lab, I have attached the rubric, could you help check over the code, and also
can you help me with the docstrings for each function.
-----------------------------------------------------------------------------


"""
import sys
import numpy as np


def read_bases(path):
    """Return a list of all sequence characters (headers removed, uppercased)."""
    bases = []
    with open(path) as fh:
        for line in fh:
            if not line.startswith(">"):
                bases.extend(line.strip().upper())
    return bases


def main(path):
    """Print base counts and print the average fraction of the GC content using NumPy"""
    arr = np.array(read_bases(path))
    for base in "ACGT":
        # TODO: print "base: count" where count = number of elements of arr equal to base
        count = int(np.sum(arr == base)) 
        print(f"{base} : {count}")

    gc = np.isin(arr, ["G","C"]).mean()
    print(f"GC fraction: {gc:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
