import itertools as IT
pc=int.bit_count
def bits(x):
 while x:y=x&-x;yield y.bit_length()-1;x-=y
def comb(x,d):return [sum(1<<k for k in s)for s in IT.combinations(x,d)]
B=[28,96,1,1,1,2,2]+[0]*4
XS=[comb(range(8),d)for d in range(4)];BS=[comb(range(8,19),d)for d in range(5)]
def hub(P):
 A=[0]*25
 def edge(i,j):A[i]|=1<<j;A[j]|=1<<i
 for b,p in enumerate(P):
  for x in bits(p):edge(8+b,x)
  for c in bits(B[b]&((1<<b)-1)):edge(8+b,8+c)
 H=8;left=set(bits(P[0]))
 for l in bits(B[0]):left-=set(bits(P[0]&P[l]))
 assert len(left)==2
 for k,x in zip((23,24),sorted(left)):edge(k,x)
 for y in range(19,25):edge(H,y)
 edge(19,20);edge(21,22)
 sec=[8+b for b in range(1,11)for _ in range(2-(B[0]>>b&1)-pc(B[0]&B[b])-pc(P[0]&P[b]))]
 assert len(sec)==2
 def obj(c,d):
  G=A[:];G[23]|=1<<c;G[c]|=1<<23;G[24]|=1<<d;G[d]|=1<<24;return G
 return [obj(*sec)]+([obj(*sec[::-1])]if sec[0]!=sec[1]else[])

def valid(A):return all((14 if i==k else 2-(A[i]>>k&1))>=(A[i]&A[k]).bit_count()for i in range(25)for k in range(i+1))
