from Bio import SeqIO

motif = "ATG"


def count_motif(sequence, motif):
    count = 0

    for i in range(len(sequence) - len(motif) + 1):
        if sequence[i:i + len(motif)] == motif:
            count += 1

    return count


for record in SeqIO.parse("example.fasta", "fasta"):

    seq = str(record.seq)

    hits = count_motif(seq, motif)

    print(record.id, hits)
