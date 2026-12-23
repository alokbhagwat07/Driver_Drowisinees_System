nums=[5,6,7,7,5,1,1,1,4,4,5]
m=[1,2,4,5,666,7,8,9,23,12,22]

hash_list=[0]*11
for num in nums:
    hash_list[num]+=1
for num in m:
    if num<1 or num>10:
         print(0)
    else:
        print(hash_list[num])