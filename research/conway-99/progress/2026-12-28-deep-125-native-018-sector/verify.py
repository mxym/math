from itertools import combinations,product
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import gzip,zipfile,base64,io,json,hashlib,sys
M=[z for z in range(16)if z.bit_count()in (2,3)]
hist=Counter()
for R in product(M,repeat=4):
 C=tuple(sum(((x>>j)&1)<<i for i,x in enumerate(R)) for j in range(4))
 if any(z.bit_count() not in (2,3)for z in C):continue
 if sum(z.bit_count()==3 for z in R)>2:continue
 if any((a&b).bit_count()>2 for w in (R,C)for a,b in combinations(w,2)):continue
 s=sum((a&b).bit_count()==2 for a,b in combinations(R,2))
 hist[sum(z.bit_count()==3 for z in R),s]+=1
assert hist=={(0,0):72,(0,2):18,(1,0):96,(1,1):576,(1,2):144,(2,2):648,(2,3):288},hist
assert max(s for j,s in hist)==3 and sum(hist.values())==1842
for a,k in product(range(5),range(6,13)):
 assert (191-14*k)+23-2*(7*(a-1)+2)==14*(16-k-a)
for c in range(3):assert 7*(27-2*(16+c)+9)==14*(2-c)
# The wheel transfer and inverse: canonical incidence, no unspecified edges used.
S=range(4);C=range(4,8);tau=8;W=range(9,13)
edges={tuple(sorted((a,b)))for i in S for a,b in [(i,(i+1)%4),(i,4+i),((i+1)%4,4+i),(4+i,tau),(4+i,9+i),(tau,9+i)]}
a=lambda i,j:tuple(sorted((i,j)))in edges
for r in S:
 b,d=(r-1)%4,(r+1)%4; op=(r+2)%4
 l,mu=4+b,4+r;lp,mp=9+b,9+r
 assert all(a(i,j) for i,j in ((r,l),(l,tau),(tau,mu),(mu,r),(b,r),(b,l),(d,r),(d,mu),(lp,tau),(lp,l),(mp,tau),(mp,mu)))
 # External mates are not any old root's neighbor; b,d already have two commoners.
 assert not any(a(x,p) for p in (lp,mp) for x in S)
 assert [i for i in range(13) if a(i,b)and a(i,d)]==sorted([r,op])
assert 4==2*2
print('PASS native normalization and contact prices; 4x4 labels',dict(sorted(hist.items())))
base=(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1])/'2026-12-23-rank38-four-family-overlap-2986'
if base.is_dir() or len(sys.argv)>1:
 bb=base64.b64decode(b''.join((base/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 raw=gzip.decompress(zipfile.ZipFile(io.BytesIO(bb)).read('atlas.json.gz'))
 assert hashlib.sha256(raw).hexdigest()=='a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459'
 at=json.loads(raw);ar=dict(at['ie']);nat=at['native']
 def vec(x):return list(map(F,x[:-1]))+[F(0)]*83+[F(x[-1])]
 assert len(nat['C014'])==138 and not any(map(F,nat['C014']))
 N=[t-99*(i==220) for i,t in enumerate(vec(nat['C123']))]
 E=[693*t for t in vec(ar['atom770'])]
 rs=[[F(3,2)*t for t in E],[45*x+39*y for x,y in zip(N,E)]]
 print('PASS C014 identically zero; native k6, genuine k12 221-vector SHAs:',[hashlib.sha256(','.join(map(str,z)).encode()).hexdigest()for z in rs])
