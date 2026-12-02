import requests
from Bio import SeqIO
from io import StringIO
from collections import Counter

#Retrieve CYP2D6 from UniProt
accession = "P10635"

url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"

response = requests.get(url, timeout=30)
response.raise_for_status()

record = SeqIO.read(StringIO(response.text), "fasta")

sequence = str(record.seq)

#count amino acids

amino_acid_counts = Counter(sequence)

print("\nCYP2D6 AMINO ACID ANALYSIS")
print("=" * 40)

print(f"Protein Length: {len(sequence)}")

print("\nAMINO ACID COUNTS")
print("-" * 40)

for amino_acid, count in sorted(amino_acid_counts.items()):
    percentage = (count / len(sequence)) * 100

    print(
        f"{amino_acid}: {count}"
        f"({percentage:.2f}%)"
    )
print("\nSPECIFIC AMINO ACIDS")
print("-" * 40)

for amino_acid in ["A", "G", "L", "P", "R", "W"]:
    print(
        f"{amino_acid}: "
        f"{amino_acid_counts[amino_acid]}"

    )