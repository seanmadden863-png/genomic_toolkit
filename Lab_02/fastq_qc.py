#!/usr/bin/env python3
"""FASTQ read QC. Complete each TODO. Run: python3 fastq_qc.py data/reads.fastq

A FASTQ record is four lines: @id, sequence, '+', quality. A Phred quality score
is ord(char) - 33.
"""
import sys


def main(path):
    n = 0
    total_len = 0
    total_qual = 0
    total_qbases = 0
    with open(path) as fh:
        while True:
            header = fh.readline()
            if not header:
                break
            seq = fh.readline().strip()
            plus = fh.readline()
            qual = fh.readline().strip()
            # Incrementing the n total
            n+=1
            # Added sequnce length to the total length 
            total_len += len(seq)
            # Sum of phred scores to total 
            total_qual += sum(ord(c) - 33 for c in qual)
            # Total bases together
            total_qbases += len(qual)
    print(f"reads: {n}")
    #Printing the mean read lengths with the equation rounded to 1 decimal
    print(f"mean read length:{total_len/n:.1f}")
    #Printing the mean Phred quality rounded to 2 decimals
    print(f"mean quality (Phred): {total_qual/total_qbases:.2f}")

if __name__ == "__main__":
    main(sys.argv[1])
