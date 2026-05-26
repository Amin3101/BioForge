

import Mini1_M1
import Mini1_M2
import Mini1_M3
import Mini1_M4
import Mini1_M5
import Mini1_M6


codon_map = {
"UCU":"S","CCU":"P","ACU":"T","GCU":"A","GUU":"V","CAU":"H","CAA":"Q","AAU":"N","AAA":"K","UUU":"F","UUA":"L","AUU":"I","AUG":"M","UAU":"Y","UGU":"C","UGG":"W","CGU":"R","GGU":"G","GAU":"D","GAA":"E",
"UCC":"S","CCC":"P","ACC":"T","GCC":"A","GUC":"V","CAC":"H","CAG":"Q","AAC":"N","AAG":"K","UUC":"F","UUG":"L","AUC":"I","AUA":"I","UAC":"Y","UGC":"C","CGA":"R","GGC":"G","GAC":"D","GAG":"E",
"UCA":"S","CCA":"P","ACA":"T","GCA":"A","GUA":"V","CCG":"P","ACG":"T","GCG":"A","GUG":"V","AGU":"S","AGC":"S","CUU":"L","CUC":"L","CUA":"L",
"CUG":"L","AGA":"R","AGG":"R","GGA":"G","GGG":"G"
}


def read_fasta_input():
    print("Enter your text. For end press new line.")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines)


def run_pipeline(fasta_input):

    dct1 = Mini1_M1.parse_and_validate_fasta(fasta_input)
    if not (isinstance(dct1, dict) and len(dct1) > 1):
        print("Output of Madule1 is invalid.")
        return

    dct2 = Mini1_M2.compute_reverse_complement(dct1)
    if not (isinstance(dct2, dict) and len(dct2) > 1):
        print("Output of Madule2 is invalid.")
        return

    dct3 = Mini1_M3.orf_finder(dct2, codon_map)
    if not (isinstance(dct3, list) and len(dct3) >= 1):
        print("Output of Madule3 is invalid.")
        return

    dct4 = Mini1_M4.Weight_Calculate(dct3)
    if not (isinstance(dct4, list) and len(dct4) >= 1):
        print("Output of Madule4 is invalid.")
        return

    dct5 = Mini1_M5.Filter_Annotate(dct4)
    if not (isinstance(dct5, list) and len(dct5) >= 1):
        print("Output of Madule5 is invalid.")
        return

    Final_Report = Mini1_M6.Report_Generator(dct5)
    if isinstance(Final_Report, str) and len(Final_Report.split("\n")) >= 3:
        print(Final_Report)
    else:
        print("Output of Madule6 is invalid.")


def main():
    fasta_input = read_fasta_input()
    run_pipeline(fasta_input)


if __name__ == '__main__':
    main()

