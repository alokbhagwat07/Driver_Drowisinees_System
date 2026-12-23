# Brutrforce solution
arr=[5,9,1,2,4,7,3,1]
n=len(arr)
target=13

for i in range(0,n-1):
    for j in range(i+1,n):
        if arr[i]+arr[j]==target:
            print([i,j])

# Optimal Solution

arr2 = [5, 9, 1, 2, 4, 7, 3, 1]
target1 = 13

hash_dic = {}

for i in range(len(arr2)):
    rem = target1 - arr2[i]

    if rem in hash_dic:
        print(hash_dic[rem], i)
        break
    else:
        hash_dic[arr2[i]] = i




















arr3= [5, 9, 1, 2, 4, 7, 3, 1]
a=len(arr3)
target3=12

dict_mot={}

for i in range(a):
    rem = target3 -arr3[i]
    if rem in dict_mot:
        print(dict_mot[rem],i)
        break
    else:
        dict_mot[arr3[i]]=i
