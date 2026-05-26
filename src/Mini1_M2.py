def compute_reverse_complement(dct1):               #dict1 == ورودی ماژول یک 

    
    forward = dct1["sequence"]                  #  گرفتن رشته اصلی

    rev_forward = forward[::-1]                     #  معکوس کردن رشته


    reverse_complement = ""                         #  ساخت رشته مکمل معکوس


    for base in rev_forward:
        if base == "A":
            reverse_complement += "T"
        elif base == "T":
            reverse_complement += "A"
        elif base == "C":
            reverse_complement += "G"
        elif base == "G":
            reverse_complement += "C"

    dna_result = {
        "forward": forward,
        "reverse_complement": reverse_complement
    }                                           #  ساخت دیکشنری خروجی


    return dna_result
