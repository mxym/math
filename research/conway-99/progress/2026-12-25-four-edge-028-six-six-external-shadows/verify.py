import dsgn,trades,factor
from collections import Counter
from itertools import combinations
def main():
 ds,n=dsgn.designs();assert (n,len(ds))==(225,3)
 parts=[]
 for D in ds:
  e,G=trades.pre(D);assert len(e)==6
  assert min(sum(i in pair for pair in e)for i in range(6))==max(sum(i in pair for pair in e)for i in range(6))==2
  assert not any(all(tuple(sorted(v))in e for v in combinations(tri,2))for tri in combinations(range(6),3))
  parts.append((sum(n==2 for n in Counter(e).values()),dsgn.orbit(D)[:2],len(dsgn.orbit(D)[2])))
 assert parts==[(3,(48,16),4),(1,(8,22),7),(0,(6,26),6)]
 tab=[]
 for L in ds:
  row=[]
  for K in ds:
   templates=trades.templates(L,K);row.append(len(templates))
   for F in templates:
    v=Counter((i,j)for e,t in F for i in e for j in t)
    m=[2-v[i,j]for i in range(6)for j in range(6)]
    assert min(m)>=0 and sum(m)==48 and 71-48-6==17
  tab.append(row)
 assert tab==[[3,4,5],[4,8,9],[5,9,24]]
 ff=list(factor.lines());assert len(ff)==17 and sum(len(f)for _,_,_,_,f in ff)==302
 print('PASS: 225 labelled six-point designs; 3 unsigned design types; 17 matching orbits; 71 complete external isolate-shadow templates; 302 one-sided E0 two-factor templates.')
if __name__=='__main__':main()
