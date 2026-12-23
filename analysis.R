suppressPackageStartupMessages({
  library(Biostrings)
})

path <- "/data/in/ec55929cdb69/P01308.fasta.txt"

seqs <- readAAStringSet(path, format = "fasta")

cat("records:", length(seqs), "\n")
cat("header:", names(seqs)[1], "\n")

for (i in seq_along(seqs)) {
  s <- seqs[[i]]
  cat("record", i, "length:", length(s), "\n")
  freq <- alphabetFrequency(s, as.prob = FALSE, baseOnly = FALSE)
  counts <- freq[freq > 0]
  cat("amino acid counts (record", i, "):\n")
  for (aa in names(counts)) {
    cat(aa, counts[[aa]], "\n")
  }
}

if (length(seqs) == 1) {
  s <- seqs[[1]]
  cat("total residues:", length(s), "\n")
  cat("distinct letters:", length(unique(strsplit(as.character(s), "")[[1]])), "\n")
}
