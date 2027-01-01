from itertools import combinations,product
from pathlib import Path
import json,base64,gzip,sys,hashlib,collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
import frames as fr
def check(L,ex,pr):
 xs,sug,adj,mm,G=ex
 tr=[(1<<j)|(3<<(6+2*j))for j in range(6)]+[7<<18,7<<21]
 s0=sum(tr[j]for j in (0,2,4,6));s1=sum(tr[j]for j in (1,3,5,7))
 colors=[1 if s0>>a&1 else -1 for a in range(24)]
 new=[18+3*s+next(k for k,j in enumerate(range(1-s,6,2))if sug[s]>>j&1)for s in (0,1)]
 c1=sum(1<<(x if x is not None else new[j%2]) for j,x in enumerate(xs))
 def fields(m,j,w):
  def vd(t):return (3*((t>>j)&1)if j>=0 else 0)-(m&t).bit_count()
  u=[]
  for t in (63,c1):
   h=vd(t)
   if (h+w)%2 or abs(h+w)>2 or abs(h-w)>2:return
   u.extend(((h+w)//2,(h-w)//2))
  u.extend(vd(t)+(-1 if k%2==0 else 1)*w for k,t in enumerate(tr))
  return u+[1+vd(s0)-2*w,1+vd(s1)+2*w]
 ys=[fields(m,j,colors[j])for j,m in enumerate(G)]
 assert all(y is not None for y in ys)
 pairs=list(combinations(range(24),2));pds=[]
 for k in range(4,14):
  p=sum(1<<j for j,y in enumerate(ys)if y[k]==1);d=sum(1<<j for j,y in enumerate(ys)if y[k]==-2)
  h=sum((G[j]>>l)&1 for j,l in pairs if p>>j&1 and p>>l&1)
  if p.bit_count()+d.bit_count()>3 or d.bit_count()>1 or d and h or h and p.bit_count()==3 and h!=3:
   assert pr is None;return 'board',0
  pds.append((p,d,h))
 g,e,D,Y,C=fr.before(L)
 for j in range(6):e[1<<j]-=1
 roles=sorted(e);masks=[];ev=[];ty=[]
 for r in roles:
  a,b=C(r);w=a-b
  for m0,ma,mb in product(D[r],(0,1<<18,1<<19,1<<20),(0,1<<21,1<<22,1<<23)):
   m=m0|ma|mb
   if w==1 and ma and m0&s0 or w==-1 and mb and m0&s1:continue
   if any((m&h).bit_count()+((m>>j)&1)>2 for j,h in enumerate(G)):continue
   y=fields(m,-1,w)
   if y is None:continue
   for k,(p,d,h) in enumerate(pds):
    v=y[4+k];n=(m&p).bit_count()
    if v==1 and (p.bit_count()+d.bit_count()>=3 or h and n!=p.bit_count() or not h and p.bit_count()>=2 and n or d and(not m&d or n)):break
    if v==-2 and (d or p.bit_count()>2 or n!=p.bit_count() or h):break
    if v==-1 and d&m:break
   else:masks.append(m);ty.append(r);ev.append(y)
 if not masks:assert pr is None;return 'empty',0
 n=len(masks);B=[];eq=[]
 def add(x,y):
  if y or any(x):B.append(y);eq.append(x)
 for r in roles:add([u==r for u in ty],e[r])
 M=[[(m>>j)&1 for m in masks]for j in range(24)]
 for j in range(24):add(M[j],14-G[j].bit_count())
 for j,h in pairs:add([x*z for x,z in zip(M[j],M[h])],2-((G[j]>>h)&1)-(G[j]&G[h]).bit_count())
 for k in range(14):
  for j in range(24):
   add([a*y[k]for a,y in zip(M[j],ev)],-4*ys[j][k]-6-sum(y[k]for h,y in enumerate(ys)if G[j]>>h&1))
  if k>=4:add([y[k]in(-2,1)for y in ev],3-sum(y[k]in(-2,1) for y in ys))
 assert pr is not None
 ct,scale,bt,tt=pr
 assert ct==n and len(tt)==len(set(k for k,v in tt)) and all(type(v)==int and v and 0<=k<len(B)for k,v in tt)
 assert sum(v*B[k]for k,v in tt)==bt<0
 sums=[0]*n
 for k,v in tt:sums=[p+w*v for p,w in zip(sums,eq[k])]
 assert min(sums)>=0
 return 'price',n
def main():
 argv=sys.argv
 up=Path(argv[1]).resolve()if len(argv)>1 else fr.HERE.parent/'2027-01-02-native339-seven-frames'
 fr.loadup(up)
 data=gzip.decompress(base64.b64decode(''.join(f.read_text().strip()for f in sorted(fr.HERE.glob('price-*.b64')))))
 assert hashlib.sha256(data).hexdigest()=='4f529999316e753666850d56546d3348d58e9b50ddbfc3f1504d11d67bf21eb7'
 pr=json.loads(data);assert len(pr)==7
 ct=collections.Counter();total=0
 for L,ll in zip(fr.known,pr):
  st,v=fr.lift(L);assert len(ll)==len(v)
  tally=collections.Counter()
  for ex,p in zip(v,ll):
   k,n=check(L,ex,p);ct[k]+=1;tally[k]+=1;total+=n
  print('BOARD',tuple(L),dict(st),dict(tally),flush=True)
 assert ct=={'price':166,'board':84} and total==79320
 print('TOTAL',dict(ct),'priced columns',total,flush=True)
if __name__=='__main__':main()
