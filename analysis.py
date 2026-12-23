import collections
import os

IN_PATH = "/data/in/ec55929cdb69/P01308.fasta.txt"
OUT_DIR = "/out"

records = []
header = None
seq_parts = []
with open(IN_PATH, "r", encoding="utf-8") as fh:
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
print("Header:", records[0][0] if records else "")

seq = records[0][1] if records else ""
length = len(seq)
print("Sequence length:", length)

counts = collections.Counter(seq)
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "P01308_aa_counts.tsv"), "w", encoding="utf-8") as out:
    out.write("amino_acid\tcount\n")
    for aa in sorted(counts):
        out.write(f"{aa}\t{counts[aa]}\n")
        print(f"{aa}\t{counts[aa]}")

print("Total of counts:", sum(counts.values()))
print("Distinct symbols:", len(counts))
