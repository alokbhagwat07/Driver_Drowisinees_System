n=int(input("Enter The Number Want to Reverse:"))
x=n
r=0
while n>0:
    d=n%10
    r=r*10+d
    n=n//10
print("The Reverse Number Is:", r)
