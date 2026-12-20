from itertools import product,permutations,combinations_with_replacement
import sys
def shapes(n):
 dsum=27-2*n;P=list(permutations(range(3)));H=sorted(set(tuple(3*p[i]+s[j]if not v else s[j]*3+p[i] for i in range(3)for j in range(3))for p,s,v in product(P,P,(0,1))));out=set()
 for q in combinations_with_replacement(range(9),dsum):
  d=tuple(q.count(i)for i in range(9));r=[sum(d[3*i:3*i+3])+n-9 for i in range(3)];c=[sum(d[i::3])+n-9 for i in range(3)]
  if min(r+c)<0 or max(r+c)>7 or max(d)>3 or any(6-2*d[i]-n+r[i//3]+c[i%3]<0 for i in range(9)):continue
  if any(tuple(d[j]for j in h)<d for h in H):continue
  out.add(d)
 return sorted(out)
if __name__=='__main__':
 for v in shapes(int(sys.argv[1])):print(*v)
