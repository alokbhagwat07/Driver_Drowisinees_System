'''n=1234
total=0

while n>0:
    d=n%10
    total=total+d
    n=n//10

print("The Sum Of Total Is:",total)'''

'''n=24613561
odd=0
while n>0:
    d=n%10

    if d%2!=0:
        odd= odd+ 1  
    n =n //10

print("The count of odd number is:",odd )


n=274938
big=0

while n >0 :
    d=n%10 

    if d > big:
        big=d
    n=n//10


print("Largest digit is:", big)


n=274938
small=n

while n > 0:
    d=n%10
    if d < small:
        small=d
    n=n//10 
print("The Small Number Is:", small)


n=3255
found=False

while n > 0:
    d =n  % 10

    if d == 0:
        found =True
    n=n//10

if found:
    print("Zero is Present...")
else:
    print("Not Zero")'''

n = 122233
prev = -1
count = 0

while n > 0:
    d = n % 10
    
    if d == prev:
        count = count + 1
        
    prev = d
    n = n // 10

if count > 0:
    print("Consecutive repeats:", count)
else:
    print("No consecutive same digits")

