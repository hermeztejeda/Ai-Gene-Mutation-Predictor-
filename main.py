dna = "ATCTGACCTGTTGTGCTCACTGCTTAGGACCCTCCAAAGGTTTACCCACCTGTCCCAGCTGAGAAGAGGAAGCCCATCCGGGTGCTGTCTCTCTTTGATGGAATCGCTACAGGTGAGGGG"
valid_dna = dna.upper()

rna = dna.replace('T', 'U')

valid_bases = ('A', 'U', 'C', 'G')
is_valid = True

for base in rna:
    if base not in valid_bases:
        print('Invalid base:', base)
        is_valid = False
if len(rna) % 3 != 0:
    print('Sequence lenght must be multiple of 3')
    is_valid = False

codons = []
for i in range(0,len(rna),3):
    codon = rna[i:i+3]
    codons.append(codon)
genetic_code = {
'UUU': 'Phenyalanine',
'UUC': "Phenylalanine", 
'UUA': 'Leucine',
'UUG': 'Leucine',
'UCU': 'Serine',
'UCC': 'Serine',
'UCA': 'Serine',
'UCG': 'Serine',
'UAU': 'Tryosine',
'UAC': 'Tyrosine',
'UAA': "Stop",
'UAG': 'Stop',
'UGG': 'Tryptophan',
'CUU': 'Leucine',
'CUC': "Leucine",
'CUA': "Leucine",
'CUG':'Leucine',
'CCU': 'Proline',
'CCC': 'Proline',
'CCA': 'Proline',
'CCG': ' Proline',
'CAU': 'Histidine',
'CAC': 'Histidine',
'CAA': "GLutamine",
'CAG': 'Glutamine',
'CGU': 'Arginine',
'CGC': 'Arginine',
'CGA': "Argine",
'CGG': 'Arginine',
'AUU': 'Isoleucine',
'AUC': 'Isoleucine',
'AUA': 'isoluecine',
'AUG': "Isoleucine",
}



