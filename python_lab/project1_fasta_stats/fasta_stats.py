from Bio import SeqIO

for record in SeqIO.parse("example.fasta", "fasta"):

    seq = str(record.seq)

    length = len(seq)

    g = seq.count("G")
    c = seq.count("C")

    gc = (g + c) / length * 100

    print("ID:", record.id)
    print("Length:", length)
    print("GC %:", round(gc, 2))
    print()
