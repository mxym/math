# Reuse the published orientation, center rows, signed-norm branch enumeration and overflow-safe replay.
from pathlib import Path
import sys,inspect
from collections import Counter
import json,numpy as np,base64,zlib
s=(Path(sys.argv[4])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0]
z={};exec(s,z);m=z['m'];phy35=z['phy35'];make35=z['make35'];replay=z['replay'];dec=z['dec']
def d2rows(B,rr):
 E,b,K,d,ne=rr;n=len(B)+1;Q=E[n:n+n-1];V=[(0,0)]+[(x,y)for x,y,l in B];N=[64]+[l for x,y,l in B]
 rows=[];cost=[]
 def add(x,b):rows.append(x.astype(np.int64));cost.append(b)
 R2=(K==0)&(d==2)
 for i in range(1,n):
  neg=((-V[i][0])%7,(-V[i][1])%7)
  if neg not in V:continue
  j=V.index(neg)
  if j<i:continue
  cap=R2&(Q[i-1]==1)
  add(-cap.astype(int),-min(N[i],N[j]))
  add(((K==i)&(Q[j-1]>0)).astype(int)-cap,0)
  add(((K==j)&(Q[i-1]>0)).astype(int)-cap,0)
 # Each two-neighbor exterior station is the unique cap of a private opposite edge, and these H-edges are a matching.
 return np.vstack([E,rows]),np.r_[b,cost],K,d,ne

def getmom():
 raw=(Path(sys.argv[3])/'verify.py').read_text().split("if __name__=='__main__':")[0]
 out={}
 for t in range(6):
  v=raw.replace('for e in range(n*(27+n)//18+1):',f'for e in range({114+t},120):');assert v!=raw;dd={};exec(v,dd)
  for e,M,c,_ in dd['both'](35,7,t,64):
   if dd['walkcut'](35,7,e,t,M,c):out.setdefault((e,t),[]).append(M)
 assert sum(map(len,out.values()))==2134;return out
def data(B,rr,e,t,ms):
 E,b,K,d,ne=phy35(B,rr,e-t);v=d*(K>0);w=v*v
 E=np.vstack([E,v,-v,w,-w]);b=np.r_[b,2*e,-2*e,min(ms),-max(ms)]
 return E,b,K,d,ne
def walk(B,rr,mt,t0,T):
 E,b,K,d,ne=d2rows(B,t0);n=len(B)+1;V=np.array([[0,0]]+[[x,y]for x,y,l in B]);Q=E[n:n+n-1];ep=np.array([[0,8,2,10,4,12,6][x@x%7]for x in V]);lb=-(ep[:,None]+ep)//2;sig=lb+(V@V.T-lb)%7
 L=np.sum(sig[K,1:].T*Q,axis=0);owed=np.maximum(0,(L+4*ep[K])//7)*(K>0)
 return E,b,K,d,ne,np.where((d*(K>0)<=7+T)&(owed<=2*T)&(E[len(rr[1])+4]==1))[0]
def checktree(B,rr,mt,t0,T,rec):
 E,b,K,d,ne,ids0=walk(B,rr,mt,t0,T);seen=set();ans=Counter()
 def node(ids,cond):
  k=repr(cond);assert k in rec and k not in seen;seen.add(k);item=rec[k]
  if item==0:
   assert set(K[ids])!=set(K);ans['empty']+=1;return
  if isinstance(item,list):
   M=np.vstack([E[:ne,ids],*[mt[y][-1][ids]for y,a in cond],E[ne:,ids]])
   D=np.r_[b[:ne],[a for y,a in cond],b[ne:]].astype(np.int64)
   replay((M,D,None,None,ne+len(cond)),item);ans['integer']+=1;return
  y=tuple(item['t']);assert y in mt and y not in dict(cond);Y,Z,tot,ls,_=mt[y]
  ans['branch']+=1
  for a in ls:node(ids[(Y[ids]<=a)&(Z[ids]<=tot-a)],cond+[(y,a)])
 node(ids0,[]);assert set(rec)==seen;return ans
def main(C):
 boards=make35();mom=getmom();assert len(boards)==2046
 sums=Counter()
 for ix in [1748,1961,1970,2027]:
  B=boards[ix];*rr,mt=m.augmented(B);raw=dec(C['raw'][str(ix)])
  for (e,t),ms in sorted(mom.items()):
   if e-t<=114 or (e-t==115 and (e,t)!=(119,4)):continue
   key=f'{e},{t}';pr=raw.get(key);q=data(B,rr,e,t,ms)
   if isinstance(pr,list):
    E,b,K,d,ne,ids=walk(B,rr,mt,q,t);replay((E[:,ids],b,K,d,ne),pr);sums['root']+=1
   else:
    code=f'{ix},{e},{t}';assert code in C['tree'],(code,pr);v=checktree(B,rr,mt,q,t,dec(C['tree'][code]));print('board tree',code,v,flush=True);sums['tree']+=1
 print('strict coverage of all four boards',sums)
 assert sums==dict(tree=3,root=41)
 print('PASS E212 C212 u35 m0 real rank7 completely excluded')
if __name__=='__main__':main(json.loads((Path(__file__).parent/'prices.json').read_text()))