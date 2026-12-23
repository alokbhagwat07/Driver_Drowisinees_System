mat=[[1,2,3],[4,5,6],[7,8,9]]

row=len(mat)
col=len(mat[0])

for i in range(0,row):
    for j in range(0,col):
        print(mat[i][j],end=" ")
    print()



mat=[[1,2,3],[4,5,6],[7,8,9]]

row=len(mat)
col=len(mat[0])

for i in range(0,row):
    for j in range(0,col):
        if j>=i:
            print(mat[i][j],end=" ")
        else:
            print("*",end=" ")
    print()



mat=[[1,2,3],[4,5,6],[7,8,9]]

row=len(mat)
col=len(mat[0])

for i in range(0,row):
    for j in range(0,col):
        if j<=i:
            print(mat[i][j],end=" ")
        else:
            print("*",end=" ")
    print()


mat=[[1,2,3],[4,5,6],[7,8,9]]

row=len(mat)
col=len(mat[0])

for i in range(0,row):
    for j in range(0,col):
        if j==i:
            print(mat[i][j],end=" ")
        else:
            print("*",end=" ")
    print()