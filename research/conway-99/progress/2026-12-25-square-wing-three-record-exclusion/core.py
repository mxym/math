from itertools import permutations,product,combinations
from collections import Counter
S3=list(permutations(range(3)))
def adj(p):
 c=[0]*20
 def ed(i,j):c[i]|=1<<j;c[j]|=1<<i
 for i in range(4):
  j=(i+1)%4;ed(i,j);ed(4+i,4+j);ed(i,4+i)
  for a in range(3):
   v=8+3*i+a;ed(i,v);ed(4+(i if not a else i^2),v)
   ed(v,8+3*j+p[i][a])
 return c
def b(c):
 return [79]+[14-x.bit_count()for x in c]+[2-(c[i]>>j&1)-(c[i]&c[j]).bit_count()for i,j in combinations(range(20),2)]
def allg():
 for p in product(S3,repeat=4):yield p,adj(p)
if __name__=='__main__':
 q=Counter()
 for p,c in allg():q[min(b(c))]+=1
 print(q)
