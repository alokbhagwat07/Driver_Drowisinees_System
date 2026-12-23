# n=int(input("Enter The Number:"))

""" first_val=0
sec_val=1

for num in range(0,n):
    if(num<=1):
        next=num
    else:
        next=first_val+sec_val
        first_val=sec_val
        sec_val=next
    print(next) """

'''f=0
s=1
for i in range(n):
    print(f)
    next=f+s
    f=s
    s=next
print(next)'''

n=int(input("Enter The Number:"))

first=0
second=1

for i in range(n):
    print(first)
    next = first + second
    first = second
    second = next



