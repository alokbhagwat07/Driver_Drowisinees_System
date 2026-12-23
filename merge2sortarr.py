arr1=[1,1,2,3,4,5,6]
arr2=[1,2,3,5,6,7,8,9]

n=len(arr1)
m=len(arr2)
i,j =0,0

res=[]

while i < n and j < m:
    if arr1[i]<=arr2[j]:
        if len(res)==0 or res[-1]!=arr1[i]:
            res.append(arr1[i])
        i+=1
    else:
          if len(res)==0 or res[-1]!=arr2[j]:
            res.append(arr2[j])
          j+=1

while i<n:
     if len(res)==0 or res[-1]!=arr1[i]:
            res.append(arr1[i])
     i+=1

while j<m:
     if len(res)==0 or res[-1]!=arr2[j]:
            res.append(arr2[j])
     j+=1

print(res)
     

























nums1=[1,2,3,4,6,8,9]
nums2=[1,2,3,6,7,8,9]

n=len(nums1)
m=len(nums2)

res1=[]
i,j =0,0

while i< n and j < m:
     if nums1[i]<=nums2[j]:
      if len(res1) ==0 or res1[-1]!=nums1[i]:
           res1.append(nums1[i])
      i+=1
     else:
          if len(res1) ==0 or res1[-1]!=nums2[j]:
           res1.append(nums2[j])
          j+=1

while i<n:
     if len(res1) ==0 or res1[-1]!=nums1[i]:
           res1.append(nums1[i])
     i+=1

while j<m:
     if len(res1) ==0 or res1[-1]!=nums2[j]:
           res1.append(nums2[j])
     j+=1

print(res1)
          

