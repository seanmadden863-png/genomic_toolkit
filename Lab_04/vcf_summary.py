#!/usr/bin/env python3


"""
VCF variant summary. Complete each TODO. Run: python3 vcf_summary.py data/variants.vcf
This script reads a VCF(Virtual Contact File), and 

You may use an AI assistant to help. If you do, you MUST fill in the disclosure below,
and you are responsible for the correctness of the code -- so complete the self-test too.
"""
import sys
from collections import Counter

# --- AI-use disclosure -------------------------------------------------------
# I used Google Gemini 3.6 on thinking mode to check over the classify function to make sure my work made sense and executed.
# I also used the AI to help me find the code for 'if classify(ref, alt) == 'SNP':' as I was unsure what to call on for the function
# The prompts I used were: 'check over this function to make sure that the code makes sense and will run', and 'I am counting SNPS and indels
# in this function, what would I call and set equal to the 'SNP' to make it count both the SNPS and indels?''

# TODO: If you used an AI tool, state which one, what you used it for, and your prompt(s).
#       If you did not, write "No AI used."
# -----------------------------------------------------------------------------

"""Return 'SNP' if this is a single-base substitution, else 'indel'."""

def classify(ref, alt):


    # TODO: a SNP has len(ref) == 1 AND len(alt) == 1; otherwise it is an indel
    # Classify whether it is a SNP or indel and return the information
    if len(ref)==1 and len(alt)==1:
        kind = 'SNP'
    else: 
        kind = 'indel'

    return kind


def test_classify():
    assert classify('A', 'T') == 'SNP'
    assert classify('AT', 'A') == 'indel'
    assert classify('G', 'GTT') == 'indel'
    


def main(path):
    test_classify()                      # validate the helper before using it
    snps = indels = 0
    per_chrom = Counter()
    with open(path) as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            fields = line.rstrip("\n").split("\t")
            chrom, ref, alt = fields[0], fields[3], fields[4]
            per_chrom[chrom] += 1
            # TODO: use classify(ref, alt) to increment snps or indels
            if classify(ref, alt) == 'SNP':

                snps += 1
            else:
                indels += 1
    
    


    print(f"SNPs: {snps}")
    print(f"indels: {indels}")
    print("variants per chromosome:")
    for chrom in sorted(per_chrom):
        print(f"  {chrom}\t{per_chrom[chrom]}")

# Execute main with the first line argument as the file path
if __name__ == "__main__":            
    main(sys.argv[1])
