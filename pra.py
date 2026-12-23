n=int(input())
score={}
for _ in range(n):
    name,*line=input().split()
    scores=list(map(float,line))
    score[name]=scores
query_name=input()

marks=score[query_name]
avg=sum(marks)/len(marks)

print(f"{avg:.2f}")