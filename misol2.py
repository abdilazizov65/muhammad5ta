royhat=[("ali",85),("vali",92),("aizia",78)]
max=0
sum=0
ism1=""
for ism , ball in royhat:
    print(f"{ism} , {ball}")
    if max<ball :
        max=ball
        ism1=ism
        
    sum+=ball
print(ism1,",",max,"katasi")
print(sum/len(royhat),"ortacha bal")