#!/usr/bin/env python3
"""
Filter BLAST tabular hits with pandas. Complete each TODO.
Run: python3 blast_filter.py data/blast.tsv

"""
import sys
import pandas as pd


def main(path):
    """Reads and filters a tab serpated value with an E-Value for each one """
    cols = ["query", "subject", "evalue", "pident"]
    hits = pd.read_csv(path, sep='\t', names=cols)
    sig = hits[hits['evalue'] < 1e-5]
    best = sig.sort_values('evalue').groupby("query").first()
    print(f"significant hits: {len(sig)}")
    for query, row in best.iterrows():
        print(f"{query} -> {row['subject']}")


if __name__ == "__main__":
    main(sys.argv[1])