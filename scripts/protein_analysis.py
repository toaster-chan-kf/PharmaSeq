
import requests
from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis
from io import StringIO

# --------------------------------
# 1. Retrieve protein from UniProt
# --------------------------------

accession = "P10635"

url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"

response = requests.get(url, timeout=30)
response.raise_for_status()

# --------------------------------
# 2. Parse FASTA sequence
# --------------------------------

fasta_data = StringIO(response.text)
record = SeqIO.read(fasta_data, "fasta")

protein_sequence = str(record.seq)

# --------------------------------
# 3. Analyze protein
# --------------------------------

analysis = ProteinAnalysis(protein_sequence)

length = len(protein_sequence)
molecular_weight = analysis.molecular_weight()
isoelectric_point = analysis.isoelectric_point()
aromaticity = analysis.aromaticity()
instability = analysis.instability_index()
gravy = analysis.gravy()

# --------------------------------
# 4. Display research results
# --------------------------------

print("\nHUMAN PROTEIN ANALYSIS")
print("=" * 40)

print(f"Protein: CYP2D6")
print(f"UniProt ID: {accession}")
print(f"FASTA ID: {record.id}")

print("\nSEQUENCE INFORMATION")
print("-" * 40)

print(f"Sequence length: {length} amino acids")
print(f"Molecular weight: {molecular_weight:.2f} Da")

print("\nPROTEIN PROPERTIES")
print("-" * 40)

print(f"Isoelectric point: {isoelectric_point:.2f}")
print(f"Aromaticity: {aromaticity:.3f}")
print(f"Instability index: {instability:.2f}")
print(f"GRAVY: {gravy:.3f}")

print("\nAnalysis complete!")
