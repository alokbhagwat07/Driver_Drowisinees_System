a=int(input("Enter The Number To Check The Number Is Palindrome Or Not:"))
x=a
r=0
while a>0:
    d=a%10
    r=r*10+d
    a=a//10
if(x==r):
    print("Number is palindrome...")
else:
    print("Not a palindrome...")