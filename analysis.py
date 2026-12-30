"""GC content of a single-record FASTA file, read with Biopython.

Best-practice changes relative to /work/fragment_gc.py:
- checks that the input exists and contains exactly one FASTA record
- validates the alphabet (A, C, G, T, N only) and reports any other characters
- prints every number it reports: length, G count, C count, G+C count, GC fraction
- computes the GC fraction two ways (explicit count and Biopython) and checks they agree
- writes the summary to /out so the result is saved with the run
"""
import os
import sys

from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

INPUT_PATH = "/data/in/12969527e38a/fragment.fasta"
OUTPUT_DIR = "/out"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "fragment_gc_summary.csv")
ALLOWED = set("ACGTN")


def load_single_record(path: str):
    if not os.path.exists(path):
        sys.exit(f"Input file not found: {path}")
    records = list(SeqIO.parse(path, "fasta"))
    print(f"Input: {path}")
    print(f"Records: {len(records)}")
    if len(records) != 1:
        sys.exit(f"Expected exactly 1 FASTA record, found {len(records)}")
    return records[0]


def summarise(record) -> dict:
    seq = str(record.seq).upper()
    length = len(seq)
    if length == 0:
        sys.exit("Sequence is empty")

    other = sorted(set(seq) - ALLOWED)
    print(f"Distinct characters: {''.join(sorted(set(seq)))}")
    print(f"Non-ACGTN characters: {other if other else 'none'}")

    g_count = seq.count("G")
    c_count = seq.count("C")
    gc_count = g_count + c_count
    gc_explicit = gc_count / length
    gc_biopython = gc_fraction(seq, ambiguous="ignore")

    print(f"Sequence ID: {record.id}")
    print(f"Sequence length: {length}")
    print(f"G count: {g_count}")
    print(f"C count: {c_count}")
    print(f"G+C count: {gc_count}")
    print(f"GC fraction (G+C)/length: {gc_explicit}")
    print(f"GC fraction (Biopython): {gc_biopython}")
    if abs(gc_explicit - gc_biopython) > 1e-12:
        sys.exit("GC fraction methods disagree")

    return {
        "id": record.id,
        "length": length,
        "g_count": g_count,
        "c_count": c_count,
        "gc_count": gc_count,
        "gc_fraction": gc_explicit,
    }


def main() -> None:
    record = load_single_record(INPUT_PATH)
    result = summarise(record)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as fh:
        fh.write("id,length,g_count,c_count,gc_count,gc_fraction\n")
        fh.write(
            f"{result['id']},{result['length']},{result['g_count']},"
            f"{result['c_count']},{result['gc_count']},{result['gc_fraction']}\n"
        )
    print(f"Saved summary to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
