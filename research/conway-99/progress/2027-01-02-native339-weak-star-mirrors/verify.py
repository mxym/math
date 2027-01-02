"""Exact mirror audit. Supply the published five-matched-fork directory if not a sibling."""
from pathlib import Path
from collections import Counter
import base64,gzip,hashlib,json,sys
import numpy as np
here=Path(__file__).resolve().parent
up=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else here.parent/'2027-01-02-native339-five-matched-fork'
for name,digest in [('boards.py','c436729c20d20687ecbfc4d4c9848b3cd16b1ab33b4748f6372b431788ff7f62'),('rows.py','a6448251a3911b400950c183e4a2c2da8463b98315ac354d82573eb0ef324ab5'),('proof00.txt','91763a7e80c9692d88d4d1f9026bbc6025cb4c8c3cc7fec72eb4d0478bd372c3')]:
 assert hashlib.sha256((up/name).read_bytes()).hexdigest()==digest
sys.path.insert(0,str(up)); import boards,rows as E
def roles():
 prior=json.loads(gzip.decompress(base64.b64decode((up/'proof00.txt').read_text())));parents=list(boards.rec([],list(range(64))))
 assert len(parents)==len(prior)==778 and sum(p[0]=='left' for p in prior)==313
 out=[];boardsn=0
 for ix,((L,g),p) in enumerate(zip(parents,prior)):
  part=[h for h in (3,4,7,8) if L[h].bit_count()==1]
  if p[0]!='left' or len(part)!=1:continue
  boardsn+=1;h,=part;s=E.start(g);M,b,A,ne=E.span(s)
  A=np.asarray(A,dtype=np.int64);b=np.asarray(b,dtype=np.int64)
  ad=np.array(g)[:,None]>>np.arange(18)&1;vm=np.array(M)[:,None]>>np.arange(18)&1
  v0=np.array(s[-1]);v1=np.array([E.C(m&63)for m in M]);wn=v0[:,0]-v0[:,1];we=v1[:,0]-v1[:,1]
  bk={r:[i for i,m in enumerate(M)if m&63==r]for r in {m&63 for m in M}}
  marks=[(c,z,ez)for typ,c,z,ez in E.fields(s,M)if typ==(3,39)and(min(z)==-2 or any(all(ez[i]==-2 for i in v)for v in bk.values()))]
  for j in boards.blocks[h]:
   opp=(j+3)%6;other=next(i for i in boards.blocks[h]if i!=j)
   if opp==0:continue
   tri=lambda t:[t,6+2*t,7+2*t]
   mid=tri(j);sides=[tri(other),tri(opp)]
   assert all(ad[np.ix_(a,a)].sum()==6 for a in [mid]+sides)and not ad[np.ix_(*sides)].any()
   names={}
   for v in mid:names[0,int(ad[v,sides[0]].sum()),int(ad[v,sides[1]].sum())]=v
   assert set(names)=={(0,1,0),(0,0,1),(0,1,1)}
   for n,T in enumerate(sides,1):
    for v in T:
     hit=[w for w in mid if ad[v,w]]
     assert len(hit)<=1
     k=0 if not hit else 2 if hit[0]==names[0,1,1]else 1
     names[n,k,0]=v
   assert len(names)==9
   sg=(-1)**j;wn0=sg*wn;we0=sg*we
   z=3*np.isin(np.arange(18),mid).astype(np.int64)-ad[:,mid].sum(1)-wn0;ze=-vm[:,mid].sum(1)-we0
   swap=lambda c:(0,c[2],c[1])if c[0]==0 else(3-c[0],c[1],0)
   role=[]
   for side in (0,1):
    order=[names[swap(c)if side else c]for c in sorted(names)]
    def sig(zz,ww,adj):return [tuple(map(int,k))for k in zip(zz,ww,adj[:,order]@(1<<np.arange(9)))]
    role.append((sig(z,wn0,ad),sig(ze,we0,vm)))
   out.append((ix,j,A,b,ne,role,marks))
 assert boardsn==64 and len(out)==95 and sum(not d[-1] for d in out)==20
 return out
def half(d,rows,h,side):
 ix,j,A,b,ne,names,_=d;nm,ex=names[side];sg=1-2*side
 y=np.zeros(len(b),dtype=np.int64)
 for t,i,v in rows:
  assert type(v)==int and abs(v)<10**6 and t in ('e','i')and i>=0
  if t=='i':
   if v<0:return None
   i+=ne
  elif i>=ne:return None
  if i>=len(b):return None
  y[i]+=v
 hv=lambda k:sg*h.get(k,0)
 maxcoef=max([0]+list(map(abs,h.values())))
 assert maxcoef<10**6 and sum(map(abs,map(int,y)))*max(1,int(abs(A).max()),int(abs(b).max()))+99*maxcoef<2**60
 if (y@A+np.array([hv(k) for k in ex],dtype=np.int64)).min()<0:return None
 return int(y@b)-sum(hv(k)for k in nm)
def main():
 f=roles();pairs={(i,j)for i in range(95)for j in range(i+1)}
 pool=json.loads((here/'pool.json').read_text());remaining={tuple(p)for p in json.loads((here/'open.json').read_text())}
 assert len(pool)==25 and len(pairs)==4560
 mg=10**9
 for X,Y,H in pool:
  h={tuple(x):v for x,v in H};assert len(h)==len(H)
  ls=[half(d,X,h,0)for d in f];rs=[half(d,Y,h,1)for d in f]
  used={(i,j)for i,j in pairs if ls[i]!=None and rs[j]!=None and ls[i]+rs[j]<0}
  assert used;mg=min(mg,min(-ls[i]-rs[j]for i,j in used));pairs-=used
 assert pairs==remaining and len(pairs)==36
 assert sorted({f[i][:2]for p in pairs for i in p})==[(362,2),(363,2),(374,2),(375,2),(376,2),(379,2),(380,2),(387,2),(393,4)]
 def ext(i,side):
  ix,j,A,b,n,keys,marks=f[i]; assert len(marks)==1
  c,z,ex=marks[0]
  s,t=keys[side];return set(k+(int(v),)for k,v in zip(s,z)),set(k+(int(v),)for k,v in zip(t,ex))
 for i,j in sorted(pairs):
  a,b=ext(i,0);c,d=ext(j,1)
  assert (a-(c|d)) or(c-(a|b)),(i,j)
 print('PASS 778 parents, 313 retained, 64 singleton boards, 95 good roles; 4560 mirror pairs, 25 prices reject 4524, gap >=',mg,'; 36 shared-mark named-position mismatches.')
if __name__=='__main__':main()
