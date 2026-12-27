"""No angle-four 016 pair pays opposite-anchor double halves."""
from pathlib import Path
from itertools import combinations_with_replacement
import base64,gzip,json,hashlib
dep=Path(__file__).with_name('double3_price.py').read_bytes()
assert hashlib.sha256(dep).hexdigest()=='acc3f07e59c7ede1ecd7ec2d60078612cef8e4361bdb044d817fb91066c9447d'
exec(dep.decode().split('def shell(')[0])
def Bcases():
 for kind in ('same','diff'):
  for x,y in (combinations_with_replacement(fr,2)if kind=='same' else product(fr,repeat=2)):
   p,u,m,n=x;a,b,c,d=y;xf,yf=sing(p,u);xg,yg=sing(a,b)
   if kind=='same':reqs=[[(xf,yg),(yf,xg)]]
   else:
    if not sing(m,n) or not sing(c,d):continue
    bf,cf=sing(m,n);bg,cg=sing(c,d)
    reqs=[[(xf,yg),(bf,cg)],[(xf,yg),(cf,bg)]]
   for j,r in enumerate(reqs):
    w=[];assert solve(x,y,r,one=False,collect=w)==len(w)==len(set(w))
    yield (kind,x,y,j,w)
def stage(x,y,boards,rec):
 original_y=y
 aa,bb,cc,dd=y
 y=(aa,bb,cc,dd)
 p,u,m,n=x;S=bm(x);SY=bm(y);priv=[i for i in V if i not in x];priv2=[i for i in V if i not in y]
 ll={**dict(zip(y,x)),**dict(zip(priv2,range(16,28)))};V28=range(28);ALL=(1<<28)-1
 gmask=lambda w:bm(ll[i]for i in members(w))
 gfull=gmask(F)
 seed=[0]*28
 for i,j in combinations(V,2):
  if ed(i,j):
   for a,b in ((i,j),(ll[i],ll[j])):
    seed[a]|=1<<b;seed[b]|=1<<a
 pairs=list(combinations(V28,2))
 cols=sorted(set(w|gmask(h) for w in ext for h in ext if w&S==gmask(h)&S))
 wext=len(cols);allb=(1<<len(cols))-1
 def fg(ips):return sum(1<<k for k,w in enumerate(cols)if ips(w))
 P=[fg(lambda w:bit(w,i)) for i in V28]
 high=[fg(lambda w:(w&ms).bit_count()==4) for ms in (F,gfull)]
 def u(ls):
  s=0
  for l in ls:s|=l
  return s
 def ge23(ls):
  a=b=c=0
  for t in ls:
   c|=b&t;b|=a&t;a|=t
  return b,c
 rows=[allb]+P+[P[i]&P[j] for i,j in pairs]+high
 for fmask,gmask0 in [(F,F),(gfull,gfull)]:
  rows.append(fg(lambda w:(w&fmask).bit_count()==0))
 hist=Counter();
 for seq in boards:
  G=seed[:]
  for i,w in zip(priv,seq):
   G[i]|=gmask(w&~SY)
   for j in priv2:
    if bit(w,j):G[ll[j]]|=1<<i
  active=allb;rhs=[71]+[14-v.bit_count() for v in G]+[2-bit(G[i],j)-(G[i]&G[j]).bit_count()for i,j in pairs]
  for k,ms in enumerate((F,gfull)):
   rhs.append(8-sum((G[i]&ms).bit_count()==4 for i in V28 if not bit(ms,i)))
  for k,ms in enumerate((F,gfull)):
   # number of exterior blind vertices: 83 outside, 80 cross-edges per shore minus twice H2; total unique external nonblind = 80−8=72, so 11 zero
   rhs.append(11-sum(not(G[i]&ms) for i in V28 if not bit(ms,i)))
  if min(rhs)<0:hist['neg']+=1;continue
  for i in V28:
   s,t=ge23(P[j]for j in V28 if bit(G[i],j))
   active&=~(t|(s&P[i]))
   for h,ms in enumerate((F,gfull)):
    if not bit(ms,i) and (G[i]&ms).bit_count()==4:active&=~(high[h]&P[i])
  active&=~u(rr for rr,r in zip(rows,rhs)if r==0)
  if any(r>0 and not(rr&active)for rr,r in zip(rows,rhs)):
   hist['empty']+=1;continue


  key=','.join(map(str,seq))
  if key not in rec["c"]:
   assert list(seq) in rec["r"];hist["feasible"]+=1;continue
  proof=rec["c"][key];masses={0:active};score=0;seen=set();tri=False
  for i,z in proof:
   assert type(z) is int and z
   if type(i) is list:
    assert len(i)==3 and all(type(a)is int and 0<=a<28 for a in i) and sorted(set(i))==i and z>0;tri=True
    k=tuple(i);p,q,r=i;rr=P[p]&P[q]&P[r];score+=z
   else:
    assert type(i)is int and 0<=i<len(rows);k=i;rr=rows[i];score+=rhs[i]*z
   assert k not in seen;seen.add(k);nxt={}
   for w,h in masses.items():
    for v,hh in ((w,h&~rr),(w+z,h&rr)):
     if hh:nxt[v]=nxt.get(v,0)|hh
   masses=nxt
  assert masses and min(masses)>=0 and score<0
  hist['LP2' if tri else 'PRE']+=1
 assert hist==rec['h'] and len(rec['c'])==hist['LP2']+hist['PRE'] and len(rec['r'])==hist['feasible']
 return hist


raw=Path(__file__).with_name('b4-opposite-prices.b64').read_text().split()
data={}; used=set();hist=Counter();count=ncase=0
for line in raw:
 kind,x,y,j,h,cs,rem=json.loads(gzip.decompress(base64.b64decode(line)))
 assert kind=='diff' and rem==[];k=tuple(x),tuple(y),j;assert k not in data
 data[k]={'c':cs,'r':rem,'h':h}
for kind,x,y,j,boards in Bcases():
 if kind!='diff':continue
 ncase+=1;count+=len(boards)
 if boards:
  k=x,y,j;used.add(k);hist+=stage(x,y,boards,data[k])
assert ncase==18 and count==32 and used==set(data) and hist=={'PRE':32}
print('PASS angular-four is restricted to a single paying anchor: 18 cases, 32 boards with strictly separated integer margins.')
