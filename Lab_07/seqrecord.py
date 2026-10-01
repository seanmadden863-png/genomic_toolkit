#!/usr/bin/env python3
"""
Parse a FASTA into SequenceRecord objects and report per-record stats.


--- AI-use disclosure -------------------------------------------------------
I used Google Gemini 3.6 on thinking mode to help with checking over my code and catching a small typo bug

The prompts I used were: "Hey gemini here is some code I wrote for my class I have attached, are there any errors or problems with the code, the output 
matches what im looking for"
-----------------------------------------------------------------------------


"""
import sys


class SequenceRecord:
    """Class for a FASTA sequence record that has an identifier and a sequence"""
    def __init__(self, identifier, seq):
        """Stores the identifier as well making sequence in uppercase"""
        self.identifier = identifier
        self.seq = seq.upper()

        illegal_base = set(self.seq) - set('ATCG')
        if illegal_base:
            raise ValueError(f"Illegal Bases: {sorted(illegal_base)}")
        

    def __len__(self):
        # TODO: return the length of the stored sequence
        return len(self.seq)

    def gc_content(self):
        # TODO: return the fraction of G or C bases in the stored sequence
        if not self.seq:
            return 0.0
        return sum(b in 'GC' for b in self.seq) / len(self.seq)
        


def read_fasta(path):
    """Yield SequenceRecord objects from a FASTA file."""
    identifier, seq = None, []
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith(">"):
                if identifier is not None:
                    yield SequenceRecord(identifier, "".join(seq))
                identifier, seq = line[1:], []
            else:
                seq.append(line)
    if identifier is not None:
        yield SequenceRecord(identifier, "".join(seq))


def main(path):
    for record in read_fasta(path):
        print(f"{record.identifier}\t{len(record)}\t{record.gc_content():.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
