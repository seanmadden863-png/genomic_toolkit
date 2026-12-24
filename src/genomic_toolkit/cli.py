import argparse
from genomic_toolkit import vcf_summary, bed_summary, fastq_qc


def main():
    parser = argparse.ArgumentParser(
        prog="genomic-toolkit",
        description="Modular bioinformatics CLI for parsing and summarizing genomic formats",
    )
    parser.add_argument("--version", action="version", version="genomic-toolkit 0.1.0")
    parser.parse_args()

    subparsers = parser.add_subparsers(dest="command", required=True)

    # vcf-summary subcommand
    vcf_parser = subparsers.add_parser("vcf-summary", help="Summarize variants in a VCF file")
    vcf_parser.add_argument("path", help="Path to input VCF file")

if __name__ == "__main__":
    main()
