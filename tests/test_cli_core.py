import subprocess
from genomic_toolkit import bed_summary, vcf_summary


def test_vcf_classify():
    assert vcf_summary.classify("A", "G") == "SNP"
    assert vcf_summary.classify("AT", "A") == "indel"

