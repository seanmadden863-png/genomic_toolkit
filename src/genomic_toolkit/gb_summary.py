#!/usr/bin/env python3
"""
Biopython: summarize a GenBank record and count taxa in a Nexus tree.

- Bio.SeqIO handles the GenBank (.gb) format.
- Bio.Phylo handles the Nexus (.nex) phylogenetic tree format.

Run: python3 gb_summary.py data/sample.gb data/tree.nex
"""
import sys
from Bio import SeqIO, Phylo


def main(gb_path, tree_path):
    """# Parse GenBank record using Bio.SeqIO and parse Nexus tree"""
    record = SeqIO.read(gb_path, "genbank")
    organism = record.annotations['organism']
    cds = [f for f in record.features if f.type == 'CDS']
    print(f"organism: {organism}")
    print(f"CDS features: {len(cds)}")
    tree = Phylo.read(tree_path, "nexus")
    taxa = tree.count_terminals()
    print(f"tree taxa: {taxa}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
