import itertools as it,sys
from collections import Counter
def ed(W,i,j):W[i]|=1<<j;W[j]|=1<<i
def ok(W):return all((W[i]&W[j]).bit_count()+(W[i]>>j&1)<=2 for i in range(len(W))for j in range(i))
def xxlist():
 for e in it.combinations_with_replacement(it.combinations(range(4),2),4):
  if any(sum(v in p for p in e)!=2 for v in range(4)):continue
  if any(e.count((a,b))>1 for a,b in ((0,1),(2,3),(0,2),(1,3))):continue
  yield e
def outer(m):
 if m==1:
  for A,B in it.product(((1,2),(2,1),(2,3)),repeat=2):yield A,B,[(next(z for z in (1,2,3)if z not in A),next(z for z in (1,2,3)if z not in B))]
 else:
  for p in it.permutations((1,2,3)):yield (2,3),(2,3),list(zip((1,2,3),p))
def frame(m,A,B,ab,xx):
 W=[0]*35;ed(W,18,19);ed(W,20,17)
 for z in (0,9,13):ed(W,20,z)
 ed(W,9,13);ed(W,9,10);ed(W,13,14)
 if m==1:ed(W,11,12);ed(W,15,16)
 for a,b in ab:ed(W,9+a,13+b)
 for r in range(4):
  ed(W,18,9+r);ed(W,19,13+r);ed(W,21+r,18+r//2);ed(W,21+r,27+3*(r%2));ed(W,17,1+r);ed(W,1+r,21+r)
  if (m==1 and r>=2)or(m==2 and r<2):ed(W,21+r,9+A[r%2])
  else:ed(W,21+r,13+B[r%2])
 ed(W,0,17);ed(W,17,18);ed(W,17,19)
 for j,p in enumerate(xx,5):
  for x in p:ed(W,j,21+x)
 for k in range(6):
  ed(W,25+k,18+k%3)
  for l in range(k):
   if k//3==l//3 or k%3==l%3:ed(W,25+k,25+l)
 for y,p in enumerate((25,28,26,29),31):ed(W,y,20);ed(W,y,p)
 return W
def run(m,idxs=range(4)):
 ctr=Counter();outs=[]
 for xi,xx in enumerate(xxlist()):
  if xi not in idxs:continue
  for A,B,ab in outer(m):
   core=frame(m,A,B,ab,xx)
   if not ok(core):continue
   for au,bu in it.product(it.permutations((1,2,3)),repeat=2):
    W=core.copy()
    for z,a in zip((0,3,4),au):ed(W,z,9+a)
    for z,b in zip((0,1,2),bu):ed(W,z,13+b)
    if not ok(W):continue
    for ha in it.combinations(range(4),2):
     N=W.copy();sides=[]
     for k in range(4):
      h=int(k not in ha);a=2-sum(v<2 for v in xx[k])
      if not (0<=a-(h==0)<=1):break
      ed(N,5+k,9+4*h);sides.append(0 if a-(h==0) else 1)
     else:
      if sides.count(0)!=2:continue
      if not ok(N):continue
      for pa,pb in it.product(it.permutations(A),it.permutations(B)):
       U=N.copy();jj=[0,0]
       for k,h in enumerate(sides):
        ed(U,5+k,9+4*h+(pa,pb)[h][jj[h]]);jj[h]+=1
       if not ok(U):continue
       ctr['Z']+=1
       want=[2-(U[z]>>20&1)-(U[z]&U[20]).bit_count() for z in range(18)]
       if sum(want)!=16 or min(want)<0:continue
       ctr['quota']+=1
       u=tuple(w&((1<<31)-1)for w in U[:31]);key=min(tuple(sum(1<<p[j] for j in bits(u[i]))for i in inv)for p,inv in perms(m,xi,xx));key=(m,xi,key)
       if key not in gauge:
        gauge[key]=[ctr['Z'],0,U];print('NEW',m,xi,ctr['Z'],len(gauge),flush=True) if verbose else None
       gauge[key][1]+=1
       frameg[m,xi,ctr['Z']]=gauge[key][0]
 print('m',m,dict(ctr),flush=True)

from functools import lru_cache
def bits(a):
 while a:
  z=a&-a;yield z.bit_length()-1;a-=z
@lru_cache(None)
def perms(m,xi,xx):
 xx=tuple(xx);out=set()
 for ca,side,ba,bb in it.product(range(2), repeat=4):
  ex=[((i//2)^ca)*2+((i%2)^side)for i in range(4)];ne=[tuple(sorted((ex[i],ex[j])))for i,j in xx]
  for q in it.permutations(range(4)):
   if any(ne[i]!=xx[q[i]]for i in range(4)):continue
   p=[-1]*31;p[0]=0;p[17]=17;p[18:21]=[18+ca,19-ca,20]
   for i in range(4):
    p[1+i]=1+ex[i];p[5+i]=5+q[i];p[21+i]=21+ex[i]
   for h,b in enumerate((ba,bb)):
    for r in range(4):p[9+4*h+r]=9+4*(h^ca)+(r if r<2 or b==0 else 5-r)
   for j in range(6):
    c=j%3;p[25+j]=25+3*((j//3)^side)+(2 if c==2 else c^ca)
   assert sorted(p)==list(range(31));out.add((tuple(p),tuple(p.index(i)for i in range(31))))
 return sorted(out)
gauge={};frameg={};verbose=False
import json
def check(U,cert):
 W=[i&((1<<31)-1)for i in U[:31]];D=[sum((1<<j)for j in range(31)if W[i]>>j&1)for i in range(31)]
 deg=[[int(W[z]>>(18+d)&1)for d in range(3)]for z in range(18)]
 n=[]
 for i in range(4):n.append((1<<(18+i//2))|(1<<(21+i)))
 for i in range(4):n.append(1<<(18+i//2))
 for i in range(4):n.append((1<<20)|(1<<(21+i)))
 keys=[(i,j)for i in range(31)for j in range(i,31)]+[(yi,31)for yi in range(4)]+[(s,32+d)for s in [*range(18),*range(25,31)]for d in range(3)];rhs=[]
 for i,j in keys:
  if j<=30:rv=(14-W[i].bit_count()if i==j else 2-(W[i]>>j&1)-(W[i]&W[j]).bit_count())-sum((nn>>i&1)*(nn>>j&1)for nn in n)
  elif j==31:rv=1
  else:rv=sum(2-(nn&(W[i]|1<<i)).bit_count() for nn in n if nn>>(18+j-32)&1)
  if rv<0:raise ValueError('broken frame')
  rhs.append(rv)
 idx={s:i for i,s in enumerate(keys)};alpha={int(i):int(v)for i,v in cert[0]};beta={tuple(k):int(v)for k,v in cert[1]};assert min(beta.values(),default=0)>=0
 a0=sum(rhs[i]*v for i,v in alpha.items())-sum(beta.values());bound=[-10**100]*6;nt=0
 def typ(p,zs,xs,yy):
  nonlocal nt,bound
  l=[2-sum(deg[z][d]for z in zs)-int(p%3==d)-sum(x//2==d for x in xs)for d in range(3)]
  if yy<0:
   ny=3-sum(sum(deg[z])for z in zs)-len(xs)
   if ny<0:return
   l[2]-=ny
   if min(l)<0 or sum(l)!=2:return
  else:
   if sorted(l[:2])!=[0,1]:return
   l[2]=1
  ps=p+25;w=tuple(sorted((*zs,ps,*(x+21 for x in xs),*((20,)if yy>=0 else ()))))
  mask=sum(1<<i for i in w)
  if any((mask&(rr|1<<i)).bit_count()>2 for i,rr in enumerate(W)):return
  f=[(idx[t],1)for t in it.combinations_with_replacement(w,2)]
  if yy>=0:f.append((idx[yy,31],1))
  f += [(idx[z,32+d],v)for z in (*zs,ps) for d,v in enumerate(l)if v]
  if any(rhs[k]==0 for k,v in f):return
  nt+=1;score=sum(alpha.get(k,0)*v for k,v in f)-sum(beta.get(t,0)for t in it.combinations(w,3));bound[p]=max(bound[p],score)
 for yy,p in enumerate((0,3,1,4)):
  for zs in it.combinations(range(17),4):
   if sum(z in (1,2,3,4)for z in zs)!=1 or sum(z in (5,6,7,8)for z in zs)!=1 or any(z in (0,9,13)for z in zs):continue
   typ(p,zs,(),yy)
 for zs in it.combinations(range(18),3):
  s=3-sum(sum(deg[z])for z in zs)
  if s<0:continue
  for p in range(6):
   for k in range(s+1):
    for xs in it.combinations(range(4),k):typ(p,zs,xs,-1)
 tot=sum(bound[p]*rhs[idx[25+p,25+p]]for p in range(6));assert nt>0 and a0>tot,(a0,tot,nt)
 return nt,a0-tot


if __name__=='__main__':
 from pathlib import Path
 proof=json.loads(Path(sys.argv[1]).read_text());run(1,[1]);assert len(gauge)==15 and sum(x[1]for x in gauge.values())==50
 ct=0
 for k,(fid,sz,U)in gauge.items():
  if str(fid)in proof:
   n,gap=check(U,proof[str(fid)]);ct+=sz;print(fid,sz,n,gap)
  else:assert fid in (5,12,13)
 assert len(proof)==12 and ct==40

