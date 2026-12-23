a=int(input("Enter The Number:"))
def fibo(num):
    if num==1 or num==0:
        return num
    return fibo(num-1)+fibo(num-2)

ans=fibo(a)
print(ans)
    