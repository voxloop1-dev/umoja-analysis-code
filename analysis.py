"""DNA sequence summary: length, GC content, reverse complement, protein translation.

Every value that is reported is printed here with a label. Input is validated
before analysis. Results are also written to /out as a one-row CSV.
"""
import sys
from pathlib import Path

import pandas as pd
from Bio.Seq import Seq

SEQUENCE = "ATGGCCATTGTAATGGGCCGCTGA"
VALID_BASES = set("ACGT")
OUT_DIR = Path("/out")


def validate(seq_str):
    """Return a list of problems with the input; empty list means valid."""
    problems = []
    if len(seq_str) == 0:
        problems.append("sequence is empty")
    bad = sorted(set(seq_str) - VALID_BASES)
    if bad:
        problems.append(f"non-ACGT characters: {bad}")
    if len(seq_str) % 3 != 0:
        problems.append(f"length {len(seq_str)} is not a multiple of 3")
    return problems


def summarize(seq_str):
    seq = Seq(seq_str)
    length = len(seq_str)
    gc_count = seq_str.count("G") + seq_str.count("C")
    gc_percent = 100.0 * gc_count / length
    rev_comp = str(seq.reverse_complement())
    protein_full = str(seq.translate(to_stop=False))
    protein_to_stop = str(seq.translate(to_stop=True))
    has_stop = "*" in protein_full
    stop_index = protein_full.find("*") if has_stop else -1
    return {
        "sequence": seq_str,
        "length_bp": length,
        "codon_count": length // 3,
        "gc_count": gc_count,
        "gc_content_percent": round(gc_percent, 2),
        "reverse_complement": rev_comp,
        "translation_full": protein_full,
        "translation_to_first_stop": protein_to_stop,
        "translation_length_aa": len(protein_to_stop),
        "stop_codon_present": has_stop,
        "stop_codon_position_aa": stop_index + 1 if has_stop else None,
    }


def main():
    seq_str = SEQUENCE.strip().upper()
    problems = validate(seq_str)
    if problems:
        print("status: input rejected")
        for p in problems:
            print(f"problem: {p}")
        return 1

    result = summarize(seq_str)
    for key, value in result.items():
        print(f"{key}: {value}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUT_DIR / "dna_sequence_summary.csv"
    pd.DataFrame([result]).to_csv(out_path, index=False)
    print(f"wrote: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
