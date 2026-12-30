import collections
import sys

PATH = "/data/in/ec55929cdb69/P01308.fasta.txt"

records = []
header = None
seq_parts = []
with open(PATH, "r", encoding="utf-8") as fh:
    for raw in fh:
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header is not None:
                records.append((header, "".join(seq_parts)))
            header = line[1:]
            seq_parts = []
        else:
            seq_parts.append(line.replace(" ", "").upper())
    if header is not None:
        records.append((header, "".join(seq_parts)))

print("Records found:", len(records))
for hdr, seq in records:
    print("Header:", hdr)
    print("Sequence length:", len(seq))
    counts = collections.Counter(seq)
    print("Distinct characters:", len(counts))
    for aa in sorted(counts):
        print(f"  {aa}: {counts[aa]}")
    nonstd = {c: n for c, n in counts.items() if c not in "ACDEFGHIKLMNPQRSTVWY"}
    print("Non-standard residue counts:", nonstd if nonstd else "none")
    print("Standard residue total:", sum(n for c, n in counts.items() if c in "ACDEFGHIKLMNPQRSTVWY"))
