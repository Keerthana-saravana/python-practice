a=[
    [1,2,3],
    [4,5,6],
    [6,7,8]
]

for i in range(len(a)):
    sum=0
    for j in range(len(a)):
        sum+=a[i][j]
    print(sum)
