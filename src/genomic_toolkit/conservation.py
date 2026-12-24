#!/usr/bin/env python3
"""
Calculates statistics, matrix dimensions, column count, and positioms of variables in columns using NumPy with a PHYLIP file


"""
import sys
import numpy as np


def read_phylip(path):
    """Return a list of sequences (as lists of characters) from a relaxed PHYLIP file."""
    seqs = []
    with open(path) as fh:
        fh.readline()                         # first line: "<n_taxa> <length>"
        for line in fh:
            if not line.strip():
                continue
            name, seq = line.split()
            seqs.append(list(seq))
    return seqs


def main(path):
    """Compute and display per column for PHYLIP"""
    mat = np.array(read_phylip(path))
    n, cols = mat.shape

    cons = (mat == mat[0]).mean(axis=0)
    conserved = int((cons == 1.0).sum())
    variable = (np.where(cons < 1.0)[0] + 1).tolist()


    print(f"alignment: {n} sequences x {cols} columns")
    print(f"fully conserved columns: {conserved}")
    print(f"variable columns (1-based): {variable}")


if __name__ == "__main__":
    main(sys.argv[1])
