ls=[1,4,3,2,6,8,5,6,8,4,8,9]
ls1=sorted(ls)
print(f"ikkinchi eng kattasi {ls1[len(ls)-2]}")
belgi=False

while belgi==False:
    belgi=True
    for i in range(len(ls)-1):
        if ls[i]>ls[i+1]:
            ls[i],ls[i+1]=ls[i+1],ls[i]
            belgi = False

print(f"ikkinchi eng kattasi for bn {ls[len(ls)-2]}")
