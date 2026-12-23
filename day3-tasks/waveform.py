a = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
row=len(a)
col=len(a[0])
for j in range(col):
    if j%2==0:
        for i in range(row):
            print(a[i][j],end=" ")
    else:
        for i in range(row-1,-1,-1):
            print(a[i][j],end=" ")
            
