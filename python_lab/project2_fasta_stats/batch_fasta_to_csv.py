import os
import csv
from Bio import SeqIO

folder = "fasta_files"

output = open("results.csv", "w", newline="")
writer = csv.writer(output)

writer.writerow(["file", "sequence_id", "length", "gc_percent"])

for file in os.listdir(folder):

    if file.endswith(".fasta"):

        path = os.path.join(folder, file)

        for record in SeqIO.parse(path, "fasta"):

            seq = str(record.seq)

            length = len(seq)
            gc = (seq.count("G") + seq.count("C")) / length * 100

            writer.writerow([file, record.id, length, round(gc, 2)])

output.close()
