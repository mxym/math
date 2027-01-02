"""Zhang, Yongxian. Integer certificate checker, standard library only."""
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D));from model import possible,columns,rooted

def verify(P,rows,target):
 assert len(P)==len(target) and all(type(x)is int for x in P)
 dot=lambda v:sum(a*b for a,b in zip(v,P,strict=True)); assert dot(target)<0 and all(dot(v)>=0 for v in rows);return -dot(target)

def main():
 if not __debug__:raise RuntimeError('run with assertions enabled')
 s=json.loads((D/'first.json').read_text());cases=s['cases'];prices=s['prices'];rem=[];n=0;small=10**20
 for L in (1,3):
  for U in range(16):
   for a in range(16-U):
    B=15-U-a;S=list(possible(L,U,a,B))
    for N4 in range(1+B//3):
     L0,U0,a0,n4,step,j=cases[n];n+=1;assert (L,U,a,N4)==(L0,U0,a0,n4)and step in (0,7) and 0<=j<len(prices)
     small=min(small,verify(prices[j],*columns(S,L,U,a,B,N4,step)))
     if step:assert N4==0 and B<=3;rem.append((L,U,a,B))
 assert n==len(cases)==642 and len(rem)==75;print('global ledgers',n,'integer prices',len(prices),'remain',len(rem),'minimum strict gap',small)
 ix=json.loads((D/'root-prices.json').read_text());prices=ix['prices'];cases=[]
 for f in ix['shards']:cases.extend(json.loads((D/f).read_text()));
 assert len(cases)==len(rem);sur=[];cnt=0;small=10**20
 for k,case in zip(rem,cases,strict=True):
  assert list(k)==case['k'];L,U,a,B=k;S=sorted({v[:6] for v in possible(*k)if v[0]<=6 and not v[6]});orig=S.copy()
  for i,j in case['remove']:
   assert 0<=i<len(orig) and orig[i]in S and 0<=j<len(prices['28']);x=orig[i];small=min(small,verify(prices['28'][j],*rooted(k,S,x)));S.remove(x);cnt+=1
  j=case['finish']
  if j is not None:
   assert 0<=j<len(prices['15']);small=min(small,verify(prices['15'][j],*rooted(k,S,None)));continue
  assert B<=(2 if L==1 else 0);assert all(x[0]<6 or (L==1 and (B==2 and x[2:]==(0,2,0,11)or B==0 and x[2:]==(3,0,0,12)and x[1]==-1))for x in S);sur.append(k)
  if not B and any(x[0]==6 for x in S):
   rr,t=rooted(k,S,None);rows=[v+(int(x[0]==6),) for x,v in zip(S,rr[:-1],strict=True)]+[rr[-1]+(0,),(0,)*15+(-1,)];small=min(small,verify(prices['16'][case['cap']],rows,t+(2,)))
 print('rooted exclusions',cnt,'global remainder',len(sur),'minimum strict gap',small)
 assert min(b[1]for b in sur if b[0]==1)>=4 and min(b[1]for b in sur if b[0]==3)>=5
 print('PASS: every site has at most six sources; L=3 at most five. No fourfold edge, at most two triple edges; L=3 none. At most one six-site; two signatures only.')
if __name__=='__main__':main()
