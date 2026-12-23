a=float(input("Enter Your Marks Out Of 300:"))
b=a/300*100
print("Your Percentage Is:",b,"%")
if (b>300):
    print("Please Enter Valid Marks...")
elif(b>90):
    print("You got the first grade...")
elif(b>80 and b<90):
    print("You got the second grade...")
elif(b>70 and b<80):
    print("You got the third grade...")
elif(b>35 and b<70):
    print("You got the fourth grade...")
else:
    print("You are fail...")