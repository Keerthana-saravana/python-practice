arr=[1,3,2,4,4,2,7,8]
duplicate=[]
for i in arr:
    if arr.count(i)>1 and i not in duplicate:
        duplicate.append(i)

print(duplicate)


