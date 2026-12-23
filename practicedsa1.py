from time import time
import tracemalloc as tc



def sumN(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum

'''def sumN(n):
    return (n*(n+1))/2'''

tc.start()
start_time=time()
x=sumN(1000)
end_time=time()
cal_time=end_time-start_time
print(x)
print(cal_time)
print(tc.get_traced_memory())
tc.stop()


