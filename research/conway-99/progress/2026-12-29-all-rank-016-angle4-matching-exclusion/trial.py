from pathlib import Path
import sys,runpy,collections,json,os
D=Path(__file__).resolve().parent
p=runpy.run_path(str(D/'replay.py'));M=p['sibling']('margins.py')['material']
def check(t,L,U,C,r,ne,s):
 if t[0]=='s':
  _,k,v,h,l=t;assert type(k)is int and 0<=k<len(L)and type(v)is int and L[k]<=v<U[k];old=U[k];U[k]=v;check(l,L,U,C,r,ne,s);U[k]=old;old=L[k];L[k]=v+1;check(h,L,U,C,r,ne,s);L[k]=old;s['split']+=1
 else:
  assert t[0]=='p'and t[1]>=1;w=t[2];p['checkprice'](C,r,ne,w,L,U)
  W=dict(w);z=[sum(W.get(i,0)*w for i,w in c) for c in C];g=sum(v*(l if v>=0 else u)for v,l,u in zip(z,L,U))-sum(r[i]*v for i,v in W.items());assert g==t[1]
  s['integer leaves']+=1;s['min gap']=min(s.get('min gap',g),g)
def verify(row,t,s):
 o=row.split();k,id=map(int,o[1:3]);G=list(map(int,o[3:]));vk,ch,rows,col,r,ne=M(k,id,G,strong=True);L=[0]*len(vk);U=[1 if m.bit_count()>=3 else 2 if m.bit_count()==2 else 14 if m else 71 for m,_ in vk]
 check(t,L,U,col,r,ne,s)
if __name__=='__main__':
 PP=Path(sys.argv[1]);rows=(PP/'actualM0.txt').read_text().splitlines();found=sorted((PP/'LPBB').iterdir());assert len(found)==33;s=collections.Counter()
 for i in found:verify(rows[int(i.name)],json.loads(i.read_text()),s);print(i.name,dict(s),flush=True)
