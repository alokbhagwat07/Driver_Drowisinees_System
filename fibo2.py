a=int(input("Enter Number:"))
f=0
s=1

for num in range(0,a):
    if(num<=1):
        next=num

    else:
        next=f+s
        f=s
        s=next
    print(next)