n=int(input("Enter Number:"))
fact=1
if(n<0):
    print("Factorial Of Negative number not exist...")
elif(n==0):
    print("Factorial of zero is 1..")
else:
 for i in range(1,n+1):
    fact=fact*i
print("Factorial of",n,"is:",fact)