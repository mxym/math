import random,sys
rng=random.Random(730038);mode=int(sys.argv[1]);n=10
a=[[rng.randrange(7) for j in range(4)]for i in range(n)]
if mode in (1,2):a=[[0]*4 for _ in range(n)]
if mode==3:a=[[v[0],v[1],0,0]for v in a]
b=[[rng.randrange(7)for j in range(4)]for i in range(n)]
t=[rng.randrange(7)for _ in range(n)]
sites=list(range(24))+list(range(8,24));M=[sum(1<<i for i in sites[4*k:4*k+4])for k in range(n)]
print(n,255,0,1)
for i in range(n):print(i,i,M[i],int(i>=2),*a[i])
for i in range(n):
 out=[]
 for j in range(i+1):
  adj=int(i>=2 and j>=2 and i!=j and i//2==j//2)
  k=(sum(x*y for x,y in zip(a[i],b[j]))+sum(x*y for x,y in zip(a[j],b[i]))+3*t[i]*t[j])%7
  if mode==2 and i==j==0:k=1
  h=((-k)if i==j else 4-adj-k)%7
  out.append(4*h+(0 if i==j else 3 if adj else 1))
 print(*out)
