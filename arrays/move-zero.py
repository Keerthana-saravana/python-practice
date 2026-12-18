a=[1,2,0,3,0,4,6,7,0]
x=[]
for i in a:
    if i!=0:
        x.append(i)
for j in a:
    if j==0:
        x.append(i)
print(x)
