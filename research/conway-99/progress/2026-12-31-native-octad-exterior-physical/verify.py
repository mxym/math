from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from model import *
def check(z,A,lo,hi,st):
 if len(z)==2:
  w,g=z;assert w and all(type(j)==type(a)==int and 0<=j<len(A)and a>0 for j,a in w)
  c=[sum(a*A[j][0][i]for j,a in w)for i in range(len(lo))];v=sum(x*(l if x>=0 else h)for x,l,h in zip(c,lo,hi))-sum(a*A[j][1]for j,a in w)
  assert type(g)==int and v==g>0;st[0]+=1;st[1]+=len(w);st[2]=min(st[2],g);return
 assert len(z)==4;j,k,l,r=z;assert type(j)==type(k)==int and 0<=j<len(lo) and lo[j]<=k<hi[j];L=lo.copy();H=hi.copy();H[j]=k;L[j]=k+1;check(l,A,lo,H,st);check(r,A,L,hi,st)
def good(t):
 if t=='K0':return set()
 if t=='C':return {0,255}
 if t=='B':return {15,240}
 return {1<<i|16<<j for i in range(4)for j in range(4)if i!=j}|{a|16*(15^a)for a in range(16)if a.bit_count()==2}
def main():
 pr=json.loads((D/'prices.json').read_text());st=[0,0,10**30];used=set();nc=0
 for t,q in profiles().items():
  assert sum(q.values())==99;ct=Counter()
  for s,o in classes(q):
   M=Model(q,s);k=t+':'+str(s);nc+=1
   if s in good(t):
    assert o<=good(t)and M.phase=='model';ct['unexcluded']+=len(o);continue
   assert not (o&good(t))
   if M.phase in ('gram','station'):ct[M.phase]+=len(o);continue
   U,z=pr[k];used.add(k);A=M.A+[M.cut(a,d)for a,d in U];check(z,A,M.lo,M.hi,st);ct['price']+=len(o)
  assert sum(ct.values())==256;print(t,dict(ct))
 assert used==set(pr);print('PASS',nc,'symmetry classes;',len(used),'priced classes;',st[0],'strict leaves,',st[1],'terms, minimum gap',st[2])
if __name__=='__main__':main()
