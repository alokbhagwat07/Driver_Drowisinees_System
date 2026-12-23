def rec(sum ,i,n):
    if i>n:
      print(sum)
      return 
    rec(sum+i,i+1,n)

rec(0,1,4)


def rec2(n):
   if n==1:
      return 1
   return  n + rec2(n-1)
x=rec2(4)
print(x)