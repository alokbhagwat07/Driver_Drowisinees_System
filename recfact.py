def fact(num):   # using a recursion...
    if num==0 or num==1:
     return 1
    return num*fact(num-1)

a=fact(5)
print(a)
