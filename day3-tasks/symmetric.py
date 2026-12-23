a=[
    [1,2,3],
    [4,5,6],
    [6,7,8]
]
flag=True
for i in range(len(a)):
    for j in range(len(a)):
        if a[i][j]!=a[j][i]:
            flag=False
            break
if flag:
    print("symmetric")
else:
    print("not symmetric")
           