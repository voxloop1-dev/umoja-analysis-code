"""Amino-acid composition of the protein record in P01308.fasta.txt.

Reads the FASTA with Biopython, validates it, counts residues over the
20 standard amino acids, asserts the totals reconcile with the length,
and writes a CSV to /out.
"""

import os
import sys
from collections import Counter

import pandas as pd
from Bio import SeqIO

IN_PATH = "/data/in/ec55929cdb69/P01308.fasta.txt"
OUT_DIR = "/out"
OUT_CSV = os.path.join(OUT_DIR, "p01308_aa_counts.csv")
STANDARD_AA = "ACDEFGHIKLMNPQRSTVWY"


def main() -> int:
    if not os.path.isfile(IN_PATH):
        print(f"ERROR: input not found: {IN_PATH}")
        return 1

    with open(IN_PATH, "r", encoding="utf-8") as handle:
        records = list(SeqIO.parse(handle, "fasta"))

    print("record count:", len(records))
    if len(records) != 1:
        print("ERROR: expected exactly one FASTA record")
        return 1

    rec = records[0]
    seq = str(rec.seq).upper()
    print("record id:", rec.id)
    print("description:", rec.description)
    print("length (residues):", len(seq))

    counts = Counter(seq)
    nonstandard = {sym: n for sym, n in counts.items() if sym not in STANDARD_AA}
    print("non-standard symbols:", nonstandard if nonstandard else "none")

    rows = []
    for aa in STANDARD_AA:
        rows.append({"amino_acid": aa, "count": counts.get(aa, 0)})
    df = pd.DataFrame(rows)

    standard_total = int(df["count"].sum())
    print("standard residue total:", standard_total)
    assert standard_total + sum(nonstandard.values()) == len(seq), \
        "counts do not reconcile with sequence length"
    print("reconciliation check: passed")

    print("\namino_acid,count")
    for _, row in df.iterrows():
        print(f"{row['amino_acid']},{row['count']}")

    os.makedirs(OUT_DIR, exist_ok=True)
    df.to_csv(OUT_CSV, index=False)
    print("\nwrote:", OUT_CSV)
    print("rows written:", len(df))
    return 0


if __name__ == "__main__":
    sys.exit(main())
