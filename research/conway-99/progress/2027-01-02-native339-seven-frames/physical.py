from itertools import combinations
import itertools
import model
pkg={'system':model.system}
def physical(S):
 if S is None:return None
 g,e,Di,Y,C=S;n=len(g);D={r:list(vs)for r,vs in Di.items()};fields=[]
 for i in range(6):
  t=1<<i|3<<(6+2*i);sg=(-1)**i
  xyz=[(3 if t>>a&1 else 0)-(m&t).bit_count()-sg*(Y[a][0]-Y[a][1]) for a,m in enumerate(g)]
  def ok(a,b,adj):
   if -2 in (a,b) and (a!=0 and b!=0):return adj==int(1 in (a,b))
   return True
  if any(not ok(xyz[a],xyz[b],g[a]>>b&1)for a,b in itertools.combinations(range(n),2)):return None
  for r in e:
   co=C(r);D[r]=[m for m in D[r]if all(ok(x, -(m&t).bit_count()-sg*(co[0]-co[1]),m>>a&1)for a,x in enumerate(xyz)if x)]
  fields.append((t,sg,xyz))
 if any(not v for v in D.values()):return None
 ms=[(r,m)for r in sorted(e)for m in D[r]];M=len(ms)
 b,B=pkg['system'](g,e,D,Y,C);row=[[]for i in b]
 for j,col in enumerate(B):
  for k,s in col:row[k].append((j,s))
 for t,sg,xyz in fields:
  yz=[-(m&t).bit_count()-sg*(C(r)[0]-C(r)[1])for r,m in ms]
  row.append([(j,1)for j,x in enumerate(yz)if x in (-2,1)]);b.append(3-sum(x in(-2,1)for x in xyz))
 # signed short-field counts distinguish 1 or 0 doubles but not their location; use them as optional upper rows
 eq=len(row)
 for t,sg,xyz in fields:
  yz=[-(m&t).bit_count()-sg*(C(r)[0]-C(r)[1])for r,m in ms];row.append([(j,1)for j,x in enumerate(yz)if x==-2]);b.append(1-xyz.count(-2))
 # include the binary incidence of every mask in the actual class upper/lower.
 lo=[0]*M;hi=[e[r]for r,m in ms]
 for step in range(50):
  ch=False
  for k,ts in enumerate(row):
   # Every nonzero coefficient has sign +1 or -1.
   a=sum(lo[j] if s==1 else -hi[j] for j,s in ts);bb=sum(hi[j] if s==1 else -lo[j]for j,s in ts);v=b[k]
   if a>v or (k<eq and bb<v):return None
   af=v-a;bf=bb-v
   for j,s in ts:
    x,y=lo[j],hi[j]
    if s==1:
     hi[j]=min(y,x+af);lo[j]=max(x,y-bf) if k<eq else x
    else:
     lo[j]=max(x,y-af);hi[j]=min(y,x+bf) if k<eq else y
    if lo[j]>hi[j]:return None
    ch|=(x!=lo[j]or y!=hi[j])
  if not ch:break
 DD={r:[]for r in e};forced=[]
 for (r,m),a,bv in zip(ms,lo,hi):
  if bv:DD[r].append(m)
  if a:forced.append((r,m))
 # Every forced slot may name a single actual vertex without a split. Keep lexicographic order in certificates.
 return (g,e,DD,Y,C),forced
