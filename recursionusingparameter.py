# 1 to n using head
def recur(x , n):
    if n==0:
        return 
    print(x)
    recur(x,n-1)

#recur(15,4)

 # n to 1 using tail
def num(i,N):
    if i<1:
        return 
    num(i-1,N)
    print(i)
    
num(4,4)
