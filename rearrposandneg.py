arr=[-3,2,5,4,-10,-6]

pos=[]
neg=[]

for i in range(len(arr)):
    if arr[i]> 0:
       pos.append(arr[i])
    else:
       neg.append(arr[i])

n=len(arr)

for i in range(0,len(pos)):
    arr[2*i]=pos[i]
    arr[(2*i)+1]=neg[i]

print(arr)
























arr2=[1,2,3,-2,-4,-6,9,-6]
a=len(arr2)

posi=[]
negi=[]

for i in range(a):
    if arr2[i]>0:
        posi.append(arr2[i])
    else:
        negi.append(arr2[i])

for i in range(0,len(posi)):
    arr2[2*i]=posi[i]
    arr2[(2*i)+1]=negi[i]

print(arr2)














# optimal solution 

arr3=[1,2,3,-4,-5,-6]
l=len(arr3)

res=[0] * l

pos1, neg1=0,1

for i in range(0,l):
    if arr3[i]>=0:
        res[pos1]=arr3[i]
        pos1+=2
    else:
        res[neg1]=arr3[i]
        neg1+=2

print(res)


