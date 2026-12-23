a = [
    [3, 4, 5],
    [2, 6, 7],
    [1, 8, 9]
]
found=False
for i in range(len(a)):
    for j in range(len(a)):
        if a[i][j]==min(a[i]):
            if a[i][j]==max(x[i] for x in a):
                print("saddle point:",a[i][j])
                found=True
if not found:
    print("no saddle point")