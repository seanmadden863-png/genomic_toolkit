#!/usr/bin/env python3

import sys
from collections import Counter


def main(path):
    counts = Counter()
    with open(path) as fh:
        for line in fh:
            # Skips over blank spaces
            line.rstrip('\n')
            # Skips over commented spaces
            if line.startswith('#'): 
                continue
            # Splits the lines and gets rid of the tabs 
            fields = line.rstrip().split('\t')
            # Adds 1 ot the counts for the gene
            counts[fields[2]] += 1
            pass
    # Makes sure the feature types are organized tabbed downwards
    for t in sorted(counts): 
        print(t, counts[t], sep='\t')



if __name__ == "__main__":
    main(sys.argv[1])
