from itertools import combinations,product
from math import comb
def private():
 out=set()
 for t in range(4):
  pairs=list(product(range(t),range(t,6)))
  for mask in range(1<<len(pairs)):
   A=[set() for _ in range(6)]
   for i,(x,y)in enumerate(pairs):
    if mask>>i&1:A[x].add(y);A[y].add(x)
   if max(map(len,A))>4 or any(len(A[x]&A[y])>2 for x,y in combinations(range(6),2)):continue
   j=[4-len(a)for a in A];out.add((sum(j),sum(comb(z,2)for z in j)))
 return sorted(out)
def conv(a,b,limit):
 return {(x+v,y+w)for x,y in a for v,w in b if x+v<=limit[0]and y+w<=limit[1]}
def main():
 gs=private();assert min(x for x,y in gs)==10 and [y for x,y in gs if x==10]==[4]
 single={(i,comb(i,2))for i in range(8)};lim=120,60
 J=[{(0,0)}];K=[{(0,0)}]
 for i in range(12):J.append(conv(J[-1],gs,lim))
 for i in range(75):K.append(conv(K[-1],single,lim))
 print('profiles',len(gs),gs)
 for e in range(4):
  for w in range(min(15-5*e,2*comb(e,2))+1):
   x,y=120-4*e,60-9*e-w
   ok=[n for n in range(13)if any((x-i,y-j)in K[75-6*n]for i,j in J[n])]
   assert max(ok)==(11,11,10,8)[e];print(e,w,max(ok))
if __name__=='__main__':main();print('PASS: exact private-pool capacities 11, 11, 10, 8.')
