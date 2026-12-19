s1="egg"
s2="add"
d={}
for i in range(len(s1)):
    if s1[i] in d:
        if d[s1[i]]!=s2[i]:
            print(False)
            break
    else:
        d[s1[i]]=s2[i]

print(True)
    