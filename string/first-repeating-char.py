str="artificial"
seen=set()
for i in str:
    if i in seen:
        print(i)
        break
    seen.add(i)
    