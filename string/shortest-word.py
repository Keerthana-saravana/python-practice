#method 1
str="i love python language"
words=str.split()
min=words[0]
for i in words:
    if len(i)<=len(min):
        min=i
print(min)

#method 2 using sort()

str="i love python language"
words=str.split()
words.sort(key=len)
print(words[0])
