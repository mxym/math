from itertools import product, combinations, permutations
from pathlib import Path
import runpy,json
D=Path(__file__).resolve().parent
v=runpy.run_path(str(D/'verify.py'));m=v['m']
# Directed matching parities after the three-representation theorem:
# the xor of s_ij and s_ji around each triangle must be zero.
def four():
 es=list(combinations(range(4),2))
 good=0;base=set()
 for z in product(range(4),repeat=6):
  s={(a,b):z[i]//2 for i,(a,b)in enumerate(es)}|{(b,a):z[i]%2 for i,(a,b)in enumerate(es)}
  t=lambda i,j:s[i,j]^s[j,i]
  if any(t(i,j)^t(j,k)^t(i,k)for i,j,k in combinations(range(4),3)):continue
  good+=1
  u=[0,*[t(0,j)for j in (1,2,3)]]
  r={(i,j):v^u[j]for (i,j),v in s.items()}
  assert all(r[i,j]==r[j,i]for i,j in es)
  base.add(tuple(r[p]for p in es))
 assert good==512 and len(base)==64
 covered=set()
 for x in [(0,)*6,(1,0,0,0,0,0)]:
  y={p:x[k]for k,p in enumerate(es)}
  orb={tuple(y[tuple(sorted((perm[i],perm[j])))]^u[i]^u[j]^f for i,j in es)for perm in permutations(range(4))for u in product(range(2),repeat=4)for f in (0,1)}
  assert orb<=base and not covered&orb;covered|=orb
 assert base==covered
# For one overlap: the matched bit from the common positive vertex must agree.
# Independent negative-pair flips in the two receipts normalize the other bits.
def overlap():
 for z,w in product(range(8),repeat=2):
  A=m['graph']((z,0,0));B=m['graph']((w,0,0))
  adj=lambda Q:[int((0,4+i)in Q)for i in range(4)]
  if adj(A)!=adj(B):continue
  assert z//4==w//4 and z//2%2==w//2%2
def main():
 four();overlap()
 out=[]
 for fn,domain in [('four.json',{'000000':(0,)*6,'300000':(3,0,0,0,0,0)}),('overlap.json',{s:s for s in ('shared0','shared4')})]:
  z=json.loads((D/fn).read_bytes());assert set(z)==set(domain)
  for k,x in domain.items():out.append(v['check'](x,z[k]))
 print('PASS four receipts 4^6 directed matchings -> 512 -> 64 symmetric -> 2 -> 0')
 print('PASS one overlapping pair and a third receipt: both types excluded')
 print('four / overlap: (columns, terms, deficit)',out)
if __name__=='__main__':main()
