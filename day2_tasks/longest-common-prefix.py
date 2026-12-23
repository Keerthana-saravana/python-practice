s=["flower","flow","flight"]
prefix=s[0]
for word in s:
    while not word.startswith(prefix):
        prefix=prefix[:-1]
print(prefix)