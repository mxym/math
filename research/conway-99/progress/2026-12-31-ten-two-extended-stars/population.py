import collections
def board(r):
 c=r[:20:2];neg=r[1:20:2];R=collections.Counter()
 def add(a,b=1):
  if b:R[tuple(a)]+=b
 for i in range(4):add([3 if i==j else -((i-j)%2)for j in range(4)]+[0 if i==j else -1 if (i-j)%4==2 else 1 for j in range(4)])
 for i in range(4):add([-int(j in(i,(i+1)%4))for j in range(4)]+[-1]*4)
 def role(i,m):return [-int(i==j)for j in range(4)]+[-(m>>j&1)for j in range(4)]
 for i,m in zip(c,neg):add(role(i,m))
 for i in range(4):
  for g in range(5):add(role(i,15^(1<<((2+i)%4))if g==0 else 1<<(g-1)),r[20+5*i+g])
 for m,n in zip((3,5,9,6,10,12),r[40:46]):add(role(-1,m),n)
 add(role(-1,0),51-sum(i<0 for i in c)-sum(r[40:46]))
 S=list(R);N=list(R.values());assert sum(N)==99 and min(N)>0
 G=[[sum(n*s[i]*s[j]for s,n in zip(S,N))for j in range(8)]for i in range(8)]
 for i in range(8):assert G[i][i]==(23 if i<4 else 26)
 return S,N,G
