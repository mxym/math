"""Zhang, Yongxian. Local classification and the actual rank-38 price."""
from fractions import Fraction as F
from itertools import combinations
import hashlib, json, gzip, sys

# q~p=0, mate h=1. Enumerate f's signed link of q directly.
tip=set(range(14)); idx={i:i^1 for i in tip}
def patterns(fm,fp):
 zero=tip-fm-fp
 if any(idx[i] not in fp for i in fm):return set()
 out=set()
 for p in fp:
  h=idx[p]
  if h not in zero:continue
  for z in zero-{h}:
   tips=tip-{p,h}
   gneg={z};gpos=(zero&tips)-gneg
   if len(gpos)!=4: continue
   # Three private negative tips (the other negative tip of Q_q is p).
   Q=fm|gneg|{p}
   if any(idx[x] in Q for x in Q):continue
   u={x:(1 if x in fp or x in gneg else -1) for x in tips}
   if all(u[x]==-u[idx[x]] for x in tips):out.add((p,z))
 return out
# Under link permutations, the two path leaves and their positive mates can
# be fixed as (0,2) and (1,3). Enumerate the choices of remaining positives.
assert max(len(patterns({0,2}, {1,3}|set(s))) for s in combinations(range(4,14),4))==8
# Cold integer sweep of the two independent signed incidence sums, with no assumed link geometry.
mx=0
for s in range(31):
 for t in range(31-s):
  if abs(4*(s-t))<=24:mx=max(mx,s)
assert mx==18
for length in range(mx+1):
 for w in range(0,length+1,2):
  assert 2*min(w,length-w)<18
assert 99*(91-7)*344==2860704
print("8 buckets; <=18 exterior coordinates; equal even weight forbids distance 18; coefficient 4")
if len(sys.argv)>1:
 with gzip.open(sys.argv[1],"rb") as f:buf=f.read()
 assert hashlib.sha256(buf).hexdigest()=="a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459"
 row=dict(json.loads(buf)["ie"])["atom2813"]
 v=[4*2860704*F(x) for x in row]
 assert len(v)==138
 print("4B1 original coefficients SHA256:",hashlib.sha256(",".join(map(str,v)).encode()).hexdigest())
print("PASS")