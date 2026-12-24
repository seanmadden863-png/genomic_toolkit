import subprocess
from genomic_toolkit import bed_summary, vcf_summary


def test_vcf_classify():
    assert vcf_summary.classify("A", "G") == "SNP"
    assert vcf_summary.classify("AT", "A") == "indel"


def test_bed_summarize():
    count, total_bp = bed_summary.summarize("sample_data/regions.bed")
    assert count == 4
    assert total_bp == 1750


def test_cli_vcf_summary():
    result = subprocess.run(
        ["genomic-toolkit", "vcf-summary", "sample_data/variants.vcf"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "SNPs: 3" in result.stdout
    assert "indels: 2" in result.stdout
