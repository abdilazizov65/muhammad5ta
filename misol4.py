n=int (input("nechta :"))
ls=[]
for i in range(n):
    ls.append(input(f"{i+1} :"))
ls1=[]
for son in ls:
    if son not in ls1:
        ls1.append(son)

print(f"saralangan {ls1}")