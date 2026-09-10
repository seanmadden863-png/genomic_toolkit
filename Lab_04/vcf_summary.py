#!/usr/bin/env python3


"""
VCF Variant Summary and Classification

This script reads a VCF(Variant Call Format) file , and classifys the mutation variants data as either 
SNP or indel, and keeps track of the number of each. Part of the program is to use 
Return 'SNP' if this is a single-base substitution, else 'indel' to classify the SNP or indel's

--- AI-use disclosure -------------------------------------------------------
I used Google Gemini 3.6 on thinking mode to check over the classify function to make sure my work made sense and executed.

I also used the AI to help me find the code for 'if classify(ref, alt) == 'SNP':' as I was unsure what to call on for the function
The other thing I used AI for was to check over the entire document at once and explain each function to me

The prompts I used were: 'check over this function to make sure that the code makes sense and will run','' I am counting SNPS and indels
in this function, what would I call and set equal to the 'SNP' to make it count both the SNPS and indels?' and 'check over the entire document
and give me an explanation for each one of the functions?'
-----------------------------------------------------------------------------

"""
import sys
from collections import Counter

def classify(ref, alt):    # This function determines the mutation type by classifying as SNP or indel
    # Used to classify either a SNP or indel and return information
    if len(ref)==1 and len(alt)==1:
        kind = 'SNP'
    else: 
        kind = 'indel'

    return kind


def test_classify():    # This is a safety check to make sure that the known classifications work and do not crash the code as the test
    assert classify('A', 'T') == 'SNP'
    assert classify('AT', 'A') == 'indel'
    assert classify('G', 'GTT') == 'indel'
    


def main(path):     # This is the main function that keeps track of variables, skips blank spaces and # lines, updates the chromosome count, and evaluates and prints the SNPS and indels
    test_classify()                      # validates the helper before using it
    snps = indels = 0
    per_chrom = Counter()
    with open(path) as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():       # skips the comment lines starting with # and removes the blank space lines
                continue
            fields = line.rstrip("\n").split("\t")
            chrom, ref, alt = fields[0], fields[3], fields[4]
            per_chrom[chrom] += 1
            
            if classify(ref, alt) == 'SNP':

                snps += 1
            else:
                indels += 1

    # print the results for SNP's, indels, and the variants for each chromosome 
    print(f"SNPs: {snps}")
    print(f"indels: {indels}")
    print("variants per chromosome:")
    for chrom in sorted(per_chrom):
        print(f"  {chrom}\t{per_chrom[chrom]}")

# Execute main with the first line argument as the file path
if __name__ == "__main__":            
    main(sys.argv[1])
