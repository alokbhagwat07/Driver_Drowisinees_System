# Brute Force Solution
price=[7,2,1,5,6,4,8]
n=len(price)

max_profit=0

for i in range(0,n):
    for j in range(i+1,n):
        if price[j]>price[i]:
            p=price[j]-price[i]
            max_profit=max(max_profit,p)
print(max_profit)


# Optimal Solution 

price1=[7,2,1,5,6,4,8]
n1=len(price)

max_profit1=0

min_profit=float("inf")

for i in range(0,n):
    min_profit=min(min_profit,price1[i])
    max_profit1=max(max_profit1,price[i]-min_profit)

print(max_profit1)

