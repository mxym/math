"""Exact, solver-free audit of the marked-triple exclusion."""
import json
from pathlib import Path
from boards import grades,make
def main():
 V=grades();assert len(V)==12
 p=json.loads(Path(__file__).with_name('prices.json').read_text());assert len(p)==11 and [q[0]for q in p]==list(range(11))
 nc=0
 for j,n,z in p:
  C,b,u=make(V[j]);assert n==len(C)
  assert all(str(int(i))==i and 0<=int(i)<len(b)and type(v)is int for i,v in z.items())
  y=[z.get(str(i),0)for i in range(len(b))]
  assert all(not f or q>=0 for f,q in zip(u,y))and sum(v*q for v,q in zip(b,y))<0
  assert all(sum(y[i]*v for i,v in col)>=0 for col in C)
  nc+=n
 k,t,p,n=V[-1];assert (k,p,n)==(6,8,3)and all((a,b,e)==(4,2,2)for a,b,e,A,B in t)
 print('PASS: 12 genuine cube-mask necessities; 11 integer separators,',nc,'all nonnegative physical-footprint/matching columns. Last type has 8 common positives and 3 common negatives; the common-center and three-common-neighbor contradiction is proved in README.')
if __name__=='__main__':main()
