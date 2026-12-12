belgi=False
n=int (input("nechta :"))
ls=[]
for i in range(n):
    ls.append(input(f"{i+1} :"))
while belgi==False:
    belgi=True
    for i in range(len(ls)-1):
        if ls[i]>ls[i+1]:
            ls[i],ls[i+1]=ls[i+1],ls[i]
            belgi = False

print(f"pufakchali saralash {ls}")