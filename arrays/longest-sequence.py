arr = [100, 4,5, 200, 1, 3, 2]
s=set(arr)
longest=0
for i in s:
    if i-1 not in s:
        count=1
        while i+count in s:
            count+=1
        longest=max(count,longest)
print(longest)