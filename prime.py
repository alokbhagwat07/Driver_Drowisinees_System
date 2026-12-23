n= int (input("Enter Number:"))

if n<=1:
    print("The -ve and 1 are not prime numbers...")

else:

 for i in range(2,int(n**0.5)+1):
    if n % i ==0:
        print("Not Prime")
        break
 else:
    print("Prime")