from pathlib import Path
import sys,itertools,base64,gzip,json,hashlib
if not __debug__:raise RuntimeError("checks need Python without -O")
def start(root):
 global cases,roles,z,gfor
 root=Path(root).resolve()
 for name,hexsum in (("roles.py","631e4aebed1485482f0661bcd1490ac0972425f37c84b65357847eaa8faf8210"),("model.py","b6367c2532d3b9239a449d02503b707cf7f83ef006e74ba2f6fd92674ec49bdf"),("orbit.py","a606f470775e585c3331f3c1c29db0b7c880d17d41c6c1c2cf2dc81de24608f4")):
  assert hashlib.sha256((root/name).read_bytes()).hexdigest()==hexsum
 sys.path.insert(0,str(root))
 from orbit import gfor
 import model as z, roles
 d=gzip.decompress(base64.b64decode(''.join(t.read_text().strip()for t in sorted(root.glob("certificate-*.b64")))))
 assert hashlib.sha256(d).hexdigest()=="2ccfeae08724146303f7eb1cdcfdf14579df28ddd0d26988fb26b2cbc32ea4c9"
 cases=json.loads(d)
 assert [j for j,(L,t,s) in enumerate(cases) if t=="role" and sum(h.bit_count()==1 for h in L)==2]==[373,378,380,385,387,389,391]
def extract(i):
 L,t,arc=cases[i];assert t=='role'
 g=gfor(L);e,D,Y,C=z.ext(g);assert z.narrow(g,e,D,Y,C)
 assert arc[0]=='open'
 for layer in arc[1]:
  for k,s in layer.items():
   bad={m for m,_ in s};r=int(k);assert bad<=set(D[r]);D[r]=[m for m in D[r] if m not in bad]
 return (g,e,D,Y,C)
def build(i):
 S=extract(i)
 sz,R=roles.roleclasses(S)
 one=[k for k,x in enumerate(sz)if x==1]
 many=[k for k,x in enumerate(sz)if x>1]
 tag=[roles.V[k-18]for k in one[18:]]
 more=[roles.V[k-18]for k in many]
 A=[];F=[];owner=[];dom=[]
 for k,b in enumerate(one):
  st=len(A)
  for ar in sorted(R[b]):
   A.append(sum(ar[t]<<j for j,t in enumerate(one)))
   F.append(tuple(ar[t] for t in many));owner.append(k)
  dom.append(list(range(st,len(A))))
 ok=[0]*len(A)
 for a,b in itertools.combinations(range(len(A)),2):
  u,v=owner[a],owner[b]
  if u==v:continue
  h=A[a]>>v&1
  if h!=(A[b]>>u&1):continue
  d=2-h-(A[a]&A[b]).bit_count()
  if d<0:continue
  if sum(max(0,x+y-sz[j]) for x,y,j in zip(F[a],F[b],many))<=d<=sum(min(x,y) for x,y in zip(F[a],F[b])):
   ok[a]|=1<<b;ok[b]|=1<<a
 dom=[sum(1<<i for i in l)for l in dom]
 def trim(r):
  changed=True
  while changed:
   changed=False
   for t in range(30):
    for k in z.bits(r[t]):
     if any(j!=t and not (ok[k]&m) for j,m in enumerate(r)):
      r[t]^=1<<k;changed=True
    if not r[t]:return False
  return True
 assert trim(dom)
 print(i,'input',len(A),'domains',[x.bit_count() for x in dom],'graphs',[len(set(A[u]for u in z.bits(x)))for x in dom],flush=True)
 assert [sz[k] for k in many]==[39]+[4]*6+[2]*3
 assert more==[0,1,2,4,8,16,32,9,18,36]
 rows=[]
 nodes=0;cache=set()
 def rec(r):
  nonlocal nodes
  nodes+=1
  if not trim(r):return
  br=None
  for j,m in enumerate(r):
   if m.bit_count()<2:continue
   part={}
   for x in z.bits(m):part[A[x]]=part.get(A[x],0)|(1<<x)
   if len(part)>1 and (br is None or len(part)<len(br[1])):br=(j,part)
  if br is None:
   t=tuple(A[next(iter(z.bits(v)))]for v in r);assert t not in cache;cache.add(t)
   rows.append((t,r))
   return
  j,q=br
  for m in q.values():
   h=r[:];h[j]=m;rec(h)
 rec(dom)
 return more,F,S[2],rows

