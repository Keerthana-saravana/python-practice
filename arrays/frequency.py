# arr=[1,2,2,3,4,5,5,5]
# for i in (set(arr)):
#     print(i,"-",arr.count(i))


# arr=[12, 15 ,12 ,18, 20 ,15 ,12]

# for i in (set(arr)):
#     count=arr.count(i)
#     if count>1:
#         print(i,"-",count)


# arr=[5 ,2 ,5 ,3 ,2 ,5, 3, 2]
# max=[]
# for i in (set(arr)):
#     count=arr.count(i)
#     max.append(count)


arr = [5, 2, 5, 3, 2, 5,5, 3, 2]

unique = sorted(set(arr))
freq = [arr.count(i) for i in unique]
max_freq = max(freq)
for i in range(len(unique)):
    if freq[i] == max_freq:
        print(unique[i])
        break

