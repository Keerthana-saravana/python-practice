a = [
    [8, 1, 6],
    [3, 5, 7],
    [4, 9, 2]
]
n=len(a)
s=sum(a[0])
for i in range(n):
    if sum(a[i])!=s:
        print("not magic square")
        break
    col=0
    for j in range(n):
        col+=a[j][i]
    if col!=s:
        print("not magic square")
        break
else:
    print("magic square")