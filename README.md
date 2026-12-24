# genomic_toolkit

![Tests](https://github.com/seanmadden863-png/genomic_toolkit/actions/workflows/tests.yml/badge.svg)

A modular, lightweight Python toolkit for parsing, summarizing, and visualizing core bioinformatics file formats—designed with **FAIR** (Findable, Accessible, Interoperable, Reusable) software and data principles in mind.

![Volcano Plot Output](sample_data/volcano.png)

# Overview

Each module operates as a standalone utility for a standard biological data format, allowing seamless integration into larger sequencing, annotation, and expression analysis workflows.

| Module | Script | Input Format | Function |
| :--- | :--- | :--- | :--- |
| **Alignment Conservation** | `alignment_conservation/conservation.py` | PHYLIP (`.phy`) | Calculates sequence conservation metrics across multiple sequence alignments. |
| **BED Summary** | `bed_summary/bed_summary.py` | BED (`.bed`) | Summarizes genomic interval counts, lengths, and region distributions. |
| **BLAST Filter** | `blast_filter/blast_filter.py` | BLAST TSV (`.tsv`) | Filters tabular BLAST alignment hits by sequence identity and E-value thresholds. |
| **FASTA Parser** | `fasta_parser/seqrecord.py` | FASTA (`.fasta`) | Parses sequence headers and records into structured objects. |
| **FASTQ QC** | `fastq_qc/fastq_qc.py` | FASTQ (`.fastq`) | Computes read counts, length statistics, and base quality summaries. |
| **GenBank Summary** | `genbank_summary/gb_summary.py` | GenBank (`.gb`) | Extracts record metadata, sequence lengths, and feature annotations. |
| **Gene Filter** | `gene_filter/gene_filter.py` | CSV (`.csv`) | Filters gene-level tabular datasets using configurable criteria. |
| **GFF Count** | `gff_count/gff_count.py` | GFF3 (`.gff3`) | Tallies genomic feature types (genes, exons, CDS) from annotation files. |
| **Newick Tree** | `newick_tree/tree_tools.py` | Newick (`.nwk`) | Parses phylogenetic tree strings and computes basic topology metrics. |
| **PDB Tools** | `pdb_tools/pdb_tools.py` | PDB (`.pdb`) | Extracts structural metadata, chains, and atomic coordinate summaries. |
| **Sequence Composition** | `seq_composition/composition.py` | FASTA (`.fasta`) | Computes nucleotide/residue composition and GC content statistics. |
| **VCF Summary** | `vcf_summary/vcf_summary.py` | VCF (`.vcf`) | Summarizes variant records, variant types, and sample-level counts. |
| **Volcano Plot** | `volcano_plot/volcano.py` | CSV (`.csv`) | Generates differential expression volcano plots (`volcano.png`). |

---

# FAIR Principles Alignment

* **Findable:** Clear, descriptive directory and module naming mapped directly to standard biological file formats. Each module includes sample data and clear documentation.
* **Accessible:** Pure Python implementation with standard open-source licensing and self-contained sample datasets (`data/`) so any user can inspect and run tools immediately with no proprietary software required.
* **Interoperable:** Built strictly around community-standard bioinformatics formats (FASTQ, FASTA, GFF3, VCF, BED, PDB, Newick, PHYLIP, GenBank, and tabular BLAST) to fit cleanly into downstream pipelines (e.g., Snakemake, Nextflow).
* **Reusable:** Modular code structure with automated unit testing (e.g., `newick_tree/test_tree.py`) and documented example inputs so scripts can be adapted to real-world sequencing and annotation datasets.

---

# Quick Start

# Prerequisites
* Python 3.9+
* Standard Python libraries (plus `matplotlib` / `pandas` if running `volcano_plot/volcano.py`)

# Installation
```bash
git clone https://github.com/seanmadden863-png/genomic_toolkit.git
cd genomic_toolkit
pip install -e .
```

## Docker

Build and run the CLI in an isolated container:

```bash
docker build -t genomic-toolkit .
docker run --rm genomic-toolkit --help
```

