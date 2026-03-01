# Batch FASTA GC Calculator

This is my second beginner bioinformatics project using Python and Biopython.

This program reads all FASTA files from a folder and calculates the length and
GC percentage for each DNA sequence.  
The results are saved into a CSV file.

## What this project does

- Reads all .fasta files from a folder
- Reads each sequence inside each file
- Calculates sequence length and GC percentage
- Saves the results into a CSV table

## Folder structure

fasta_files/        → folder containing FASTA files  
batch_fasta_to_csv.py  
results.csv  
README.md  

## Example result

file,sequence_id,length,gc_percent  
sample1.fasta,seq1,14,57.14  
sample2.fasta,seq2,12,33.33  

## Requirements

- Python
- Biopython

## How to run

python batch_fasta_to_csv.py

## Why this project is useful

This project shows how Python can be used in bioinformatics to automate the
processing of many sequence files and convert biological data into a table
that can be used for further analysis.

