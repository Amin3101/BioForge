#تابع ساخت جدول خروجی
def Report_Generator(list_dict5):
    li=list(map(dict,list_dict5))
    if (len(li)==0):
        print('List is empty.')
        exit()

    li=sorted(li,key=lambda m: m['mw'],reverse=1)

    report="=======BioForge Analysis Report=======\n ID \t Length\t MW(kDa) \t Stand"
    report+="\n------------------------------------------------"
    
    for d in li:
        d=dict(d)
        report+=f"\n {d.get('protein_id')} \t {d.get('length')} \t {d.get('mw')} \t {d.get('strand')}"

    return report

