arr = [2, 4, 2, 2, 3, 1]
for i in arr:
    left=sum(arr[:i])
    right=sum(arr[i+1:])
    if left==right:
        print(i)
        break
