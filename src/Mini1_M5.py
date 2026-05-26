#تابع فیلتر و حاشیه نویسی داده
def Filter_Annotate(list_dict4):
    list_result=[]
    counter=0

    for dic in list_dict4:
        d=dict(dic)
        len_seq=len(d.get('sequence'))

        if len_seq>=4 and float(d.get('mw')) >=500 and  float(d.get('mw')) <=200000:
            counter+=1
            pid='BFG_'+str(counter).rjust(3,'0')

            d.update({'length':len_seq})
            d.update({'protein_id':pid})
            list_result.append(d)
        
    return list_result
