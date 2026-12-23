mat=[[5,9,2],[2,4,3]]
row=len(mat)
col=len(mat[0])

res=[[0]*row for _ in range(col)]

for i in range(0 ,row):
    for j in range(0 ,col):
        res[j][i]=mat[i][j]
print(res)