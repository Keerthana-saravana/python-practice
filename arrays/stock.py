prices=[2,3,1,4,5,6]
profit=0
for i in range(len(prices)):
    for j in range(i+1,len(prices)):
        diff=prices[j]-prices[i]
        if diff>profit:
            profit=diff
print(profit)