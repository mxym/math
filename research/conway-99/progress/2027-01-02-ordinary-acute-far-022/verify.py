"""Verify all root incidences and exact integer obstructions from scratch."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,base64,gzip,json,hashlib
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here))
from physical import *
from functools import cache
def layout():
 with TemporaryDirectory()as tmp:
  bx=str(Path(tmp)/'layout')
  a=subprocess.run([sys.executable,'-IB',str(here/'front.py')],check=True,capture_output=True)
  subprocess.run(['g++','-std=c++17','-O2',str(here/'layouts.cpp'),'-o',bx],check=True)
  b=subprocess.run([bx],input=a.stdout,capture_output=True,check=True)
 W=[]
 for line in b.stdout.decode().splitlines():
  if line.startswith('tot '):
   print(line,flush=True);continue
  _,k,e,pre,*n=line.split();W.append((int(k),int(e),tuple(map(int,n))))
 assert len(W)==len(set(W))==188
 for k,e,N in W:
  assert len(N)==22 and all(not(N[i]>>i&1) for i in range(22))
  for i,j in C(range(22),2):assert (N[i]>>j&1)==(N[j]>>i&1)and npc(N[i]&N[j])<=2-(N[i]>>j&1)
 rep={};out=[]
 for j,(k,e,N)in enumerate(W):
  key=(k,canon(k,N))
  if key not in rep:rep[key]=j;out.append((j,k,e,N))
 assert len(out)==40
 return out
@cache
def model(N,k,ch,mode):
 os,f,ls,cb,c=build(N,k,ch)
 if mode==0:
  c=[(m,j,s) for m,j,s in c if not ((m&7)&(m>>3&7)) or ((m&7)==(m>>3&7) and npc(m&7)==2)]
 T=[77]+[14-npc(z)for z in N]+cb
 for p,q in f:T.extend([4,4]+[-4*((p>>v&1)-(q>>v&1))-npc(N[v]&p)+npc(N[v]&q)for v in range(22)])
 rc=[sorted(set(y for l in row for y in l))for row in ls]
 V=[]
 for m,j,s in c:
  A=[m>>i&1 for i in range(22)]
  vec=[1]+A+[A[i]*A[t]for i,t in C(range(22),2)]
  for h in range(6):
   a=s*int(j==h);vec.extend([int(a==1),int(a==-1)]+[a*x for x in A])
  ti=[]
  if j>=0:
   mask8=mask(h for h,v in enumerate(os[j])if m>>v&1)
   ti=[j,rc[j].index((s,mask8))]
  V.append((tuple((i,d)for i,d in enumerate(vec)if d),ti))
 return tuple(T),ls,rc,tuple(c),V
def dot(a,b):assert len(a)==len(b);return sum(x*y for x,y in zip(a,b))
def certify(N,k,ch,W,mark=None,edge=0,removed=frozenset(),mode=-1):
 T,ls,rc,cols,vec=model(N,k,ch,mode);q=W[:len(T)];rhs=dot(T,q);off=len(T);gap=0
 if mark is not None:
  ma,ja,sa=mark;assert mark in cols and mark not in removed and ma&edge==edge
  i,j=bits(edge);assert N[i]>>j&1 and not (N[i]&N[j])
  F=[(mask(o[:4]),mask(o[4:]))for o in [phys(N,i,k)for i in range(6)]]
  act=[14-npc(ma)]+[2-(ma>>v&1)-npc(N[v]&ma)for v in range(22)]+[-4*sa*int(ja==i)-npc(ma&p)+npc(ma&r)for i,(p,r)in enumerate(F)]
  extra=W[off:off+len(act)];off+=len(act);rhs+=dot(extra,act)
 eta=[]
 for h,b in enumerate(rc):
  norm=W[off];v=W[off+1:off+1+len(b)];off+=1+len(b);rhs+=norm;eta.append(v)
  for l in ls[h]:assert norm-sum(t*l.count(x)for x,t in zip(b,v))<=0
 assert off==len(W)
 total=0
 for idx,(m,j,s)in enumerate(cols):
  sp,ti=vec[idx];cost=sum(q[i]*d for i,d in sp)+(eta[ti[0]][ti[1]]if ti else 0)
  if mark is None:assert cost<=0;total+=1;continue
  if (m,j,s)==mark:rhs-=cost;continue
  if m&edge==edge or (m,j,s)in removed:continue
  for v in (0,1):
   if npc(m&ma)>2-v or (v and j==ja and j>=0 and s==sa):continue
   if v and any(npc(N[t]&m)+(ma>>t&1)>2-(m>>t&1)or npc(N[t]&ma)+(m>>t&1)>2-(ma>>t&1)for t in range(22)):continue
   add=(extra[0]+sum(extra[1+t]for t in bits(m))+(s*extra[23+j]if j>=0 else 0))if v else 0
   assert cost+add<=0
   total+=1
 assert rhs>0
 return total,rhs
def main():
 D=json.loads(gzip.decompress(base64.b85decode(''.join(f.read_text().strip()for f in sorted(here.glob('cuts-*.txt'))))))
 seen=set();stat=[];phys=0
 for j,k,e,N in layout():
  op=[opts(N,phys0)for phys0 in (globals()['phys'](N,h,k)for h in range(6))]
  if not all(op):phys+=1;continue
  def read(key):seen.add(key);return D[key]
  if str(j) in D:stat.append(certify(N,k,(),read(str(j))));continue
  if j==78:
   assert len(op[0])==9
   for t in range(9):stat.append(certify(N,k,((0,t),),read('78/'+str(t))))
  else:
   assert j==180
   removed=set();pp=20
   for edge,mark,z in read('180/caps'):
    assert edge==pp;mark=tuple(mark);stat.append(certify(N,k,(),z,mark,edge,removed));removed.add(mark)
   cols=model(N,k,(),-1)[3]
   assert [a for a in cols if a[0]&pp==pp and a not in removed]==[(54,-1,0)]
   assert ((54&7),(54>>3&7))==(6,6)
   stat.append(certify(N,k,(),read('180/symmetric'),mode=0))
  model.cache_clear()
 assert set(D)==seen
 print('PASS acute far pairs per unoriented 022 <=2; graph orbits, C8 failures, strict prices, columns, min gap:',40,phys,len(stat),sum(x for x,y in stat),min(y for x,y in stat))
if __name__=='__main__':main()
