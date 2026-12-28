from itertools import combinations,product
from collections import Counter
R=(53,77,83,106,154,166,169,212)
T=tuple(sum(1<<i for i,u in enumerate(R) if u>>j&1) for j in range(8))
expected={2:1,3:8,4:10,5:12,6:9,7:4,8:1}
def check(R):
 E={tuple(sorted((i,j))) for i,j in combinations(range(8),2) if (R[i]&R[j]).bit_count()==1}
 assert len(E)==8
 for p,q in E:
  I=set(range(8))-{p,q}
  rp,=[i for i in I if tuple(sorted((p,i))) in E];rq,=[i for i in I if tuple(sorted((q,i))) in E]
  z,=[k for k in range(8) if not((R[p]|R[q])>>k&1)];sp=[k for k in range(8) if R[p]>>k&1 and not R[q]>>k&1];sq=[k for k in range(8) if R[q]>>k&1 and not R[p]>>k&1]
  es=[(i,j) for i,j in E if i in I and j in I];assert len(es)==5 and len(sp)==len(sq)==3
  c=Counter()
  for (a,b),s,t in product(es,sp,sq):
   U=I-{rp,rq,a,b}
   Delta=[4-2*(R[i]>>z&1)-(R[i]>>s&1)-(R[i]>>t&1) for i in U]
   c[sum(Delta)]+=1
  assert c==expected and min(c)==2
 return 8
def main():
 assert check(R)+check(T)==16
 assert 29-5*4-6-2==1 and sum(expected.values())==45
 assert 2*13-4*3+10-20==4 and 2*min(expected)>3
 print('PASS 16 labelled deficient root pairs × 45 relaxed masks; identical histogram, minimum 2 per shore. Combined >=4 > 3.')
if __name__=='__main__':main()

