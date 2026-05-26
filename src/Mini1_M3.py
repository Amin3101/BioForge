def orf_finder(strands, codon_map):
    results=[]
    stop_codons=["UAA","UAG","UGA"]

    for strand_name, dna_seq in strands.items():

        # تبدیل DNA به RNA 
        rna_seq=dna_seq.replace("T","U")

        for i in range(len(rna_seq)- 2):               #جست و جو برای aug
            codon =rna_seq[i:i+3]
 
            if codon== "AUG":       
                protein =""
                j = i

                while j< len(rna_seq) -2:         #ادامه تا رسیدن به کدون پایانی

                    codon=rna_seq[j:j+3]

                    if codon in stop_codons:   # پایان ORF
                        results.append({
                            "sequence":protein,
                            "strand":strand_name,
                            "start_pos": i
                        })
                        break

                    if codon in codon_map:
                        protein +=codon_map[codon]
                    else:
                        break  # کدون نامعتبر قطع پردازش

                    j+=3  # حرکت به کدون بعدی

    if not results:
        #raise IndexError("هیچ ORF معتبری وجود ندارد.")
        print("There is not any valid ORF.")

    return results

