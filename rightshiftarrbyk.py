arr=[1,2,3,5,6,7,44,55]
n=len(arr)

k=5
k= n % k

arr[:]=arr[n-k:] + arr[:n-k]

print(arr)  























arr2=[1,2,3,4,5,6,7,8]
n=len(arr2)
k=3
k=n % k

arr2[:]=arr2[n-k:]+arr2[:n-k]

print(arr2)