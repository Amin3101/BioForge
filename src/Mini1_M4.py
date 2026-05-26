
#تابه محاسبه گر وزن
def Weight_Calculate(list_translate):
    list_out=[]

    #معادل وزن هر پروتین
    wm={'A':89.09,'G':75.07,'I':131.17,'V':117.15,'F':165.19,'Y':181.19,
        'N':132.12, 'C':121.16, 'Q':146.15,'D':133.10,'R':174.20,'H':155.16,
       'L':131.17,'M':149.21,'P':115.13, 'W':204.23, 'S':105.09, 'T':119.12,
       'E':147.13,'K':146.19}

    for dic_translate in list_translate: 
        temp_dict=dict(dic_translate)
        seq=temp_dict.get('sequence')
        n=len(seq)
        weight_sum=0.0
        for ch in seq:
            weight_sum+=float(wm.get(ch))
        mw=weight_sum-((n-1)*18.015)
        temp_dict.update({'mw':round(mw,3)})
        list_out.append(temp_dict)

    return list_out


