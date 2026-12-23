s="programmming"
d={}
for ch in s:
    if ch in d:
        d[ch]+=1
    else:
        d[ch]=1
maxcount=0
maxchar=""
for ch in d:
    if d[ch]>maxcount:
        maxcount=d[ch]
        maxchar=ch
print(maxchar)
print(maxcount)