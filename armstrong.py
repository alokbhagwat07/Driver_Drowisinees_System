num=int(input("Enter The Number:"))
n=num
total=0
nod=len(str(num))

while n>0:
    d=n%10
    total=total+(d**nod)
    n=n//10
if(total==num):
    print("Armstrong")
else:
    print("Not")

   