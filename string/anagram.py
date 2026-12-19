s1="apple"
s2="silent"
if len(s1)==len(s2) and all(s1.count(i)==s2.count(i) for i in s1):
    print("anagram")
else:
    print("not anagram")
