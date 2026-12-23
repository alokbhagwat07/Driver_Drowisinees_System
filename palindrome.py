n=int(input("Enter Number for checking:"))
x=n
r=0

while n>0:
    d=n%10
    r=r*10+d
    n=n//10

if(x==r):
    print("Number Is Palindrome")
else:
    print("Number is not a Palindrome")