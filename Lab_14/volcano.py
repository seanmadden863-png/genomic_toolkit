#!/usr/bin/env python3
"""
Make a volcano plot from an expression table and save it as volcano.png.
Complete each TODO. Run: python3 volcano.py data/expression.csv

"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")               # save to a file without a display
import matplotlib.pyplot as plt


def main(path):
    df = pd.read_csv(path)
    sig = df["padj"] < 0.05


if __name__ == "__main__":
    main(sys.argv[1])
