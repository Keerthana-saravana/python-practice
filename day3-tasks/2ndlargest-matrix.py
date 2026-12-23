a=[
    [1,2,3],
    [4,5,6],
    [6,-7,8]
]
arr=[]
for row in a:
    for n in row:
        arr.append(n)
arr.sort(reverse=True)
print("2nd largest:",arr[1])
