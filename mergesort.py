right=[1,2,3,4]
left=[1,2,2,3,4,6,7,8]

def mergeso(right,left):
  res=[]
  i,j=0,0
  n,m=len(right),len(left)

  while i<n and j<m:
    if right[i]<left[j]:
      res.append(right[i])
      i+=1
    else:
      res.append(left[j])
      j+=1

  while i<n:
     res.append(right[i])
     i+=1

  while j<m:
     res.append(left[j])
     j+=1

  return res

a=mergeso(right,left)
print(a)