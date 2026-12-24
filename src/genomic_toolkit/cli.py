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

    # bed-summary subcommand
    bed_parser = subparsers.add_parser("bed-summary", help="Summarize intervals in a BED file")
    bed_parser.add_argument("path", help="Path to input BED file")

    # fastq-qc subcommand
    fastq_parser = subparsers.add_parser("fastq-qc", help="Run quality control on a FASTQ file")
    fastq_parser.add_argument("path", help="Path to input FASTQ file")

    args = parser.parse_args()

    if args.command == "vcf-summary":
        vcf_summary.main(args.path)
    elif args.command == "bed-summary":
        count, total_bp = bed_summary.summarize(args.path)
        print(f"Intervals: {count}")
        print(f"Total bp:  {total_bp}")
    elif args.command == "fastq-qc":
        fastq_qc.main(args.path)


if __name__ == "__main__":
    main()
