from pathlib import Path
import collections,itertools,runpy,hashlib
D=runpy.run_path(str(Path(__file__).resolve().with_name('shape.py')));R=D['R'];roles=D['roles'];n=29;P=range(8);N=range(8,16)
def bit(v):return sum(1<<x for x in v)
def neigh(B,i,j):return (B[i]>>j)&1
def allowed(i,x,j,y):return (x>>j&1)==(y>>i&1) and (x&y).bit_count()<=2-(x>>j&1)
def domains(B,F,G):
 S=set(F)&set(G);ret=[]
 for i in range(29):
  if i in S:ret.append([B[i]]);continue
  row0=B[i];T=G if i in F else F;P,N=bit(T[:8]),bit(T[8:]);fc=[1<<j for j in T if j not in S];assert len(fc)==13
  candidates=[]
  # Every one of the 2^13 extensions of this row is represented, without C8 menu assumptions.
  ps=[0]
  for x in fc:ps.extend(z|x for z in ps[:])
  for extra in ps:
   v=row0|extra
   if (v&P).bit_count()!=(v&N).bit_count():continue
   if any((v&B[j]).bit_count()>2-(v>>j&1) for j in range(29)if j!=i):continue
   ind=[j for j in T if v>>j&1]
   if any((B[j]&B[k]&~(1<<i)).bit_count()>=2-neigh(B,j,k) for j,k in itertools.combinations(ind,2)):continue
   candidates.append(v)
  ret.append(candidates)
 return ret
def eliminate(B,F,G):
 dom=domains(B,F,G);base=sum(map(len,dom));rounds=0
 while all(dom):
  sz=sum(map(len,dom));rounds+=1
  for i in range(n):
   for j in range(n):
    if i!=j:dom[i]=[x for x in dom[i]if any(allowed(i,x,j,y)for y in dom[j])]
    if not dom[i]:return base,rounds,i,j
  assert sum(map(len,dom))<sz,('nonempty fixed point',base,rounds)
 return base,0,next(i for i,q in enumerate(dom)if not q),-1
def main():
 # Raw unquotiented coverage check. The synthetic roles are just two externally supplied signs and the fixed signed core.
 p1=[(p,q,x)for p,q in itertools.permutations(P,2)if (R[p]&R[q]).bit_count()==1 for x in P if x not in (p,q)]
 p2=[(p,q,x)for p,q in itertools.permutations(P,2)if (R[p]&R[q]).bit_count()==1 for x in N if not(D['edge'](p,x)or D['edge'](q,x))]
 masks=[{j for j in P if R[i]>>j&1} for i in P];cols=tuple(sum((R[i]>>j&1)<<i for i in P)for j in P)
 maps=[]
 for t in itertools.permutations(P):
  a=[sum(1<<t[i] for i in P if z>>i&1)for z in cols]
  if set(a)==set(cols):maps.append((*t,*(8+cols.index(z)for z in a)))
 assert set(maps)=={tuple(m)for m in D['D']} and len(maps)==8
 def canon(x):return min(tuple(t[i]for i in x)for t in maps)
 K=set()
 for a,b in itertools.product(p1,p2):
  flip=lambda t:(t[1],t[0],t[2]);v=min((canon(a),canon(b)),(canon(flip(a)),canon(flip(b))));K.add(v)
 assert K==set(D['tables']());raw=len(p1)*len(p2)
 print('direct signed symmetry 8; raw single marks',len(p1),len(p2),'raw typed pairs',raw,'normalized',len(K))
 ct=collections.Counter();tot=0
 for a,b in sorted(K):
  F,G,B=D['board'](a,b);assert len(set(F)&set(G))==3
  if not D.get('ccok',lambda B:all((x&y).bit_count()<=2-(x>>j&1)for i,x in enumerate(B)for j,y in enumerate(B[:i])))(B):ct['old upper bound']+=1;continue
  v=eliminate(B,F,G);tot+=1;ct[v[1]]+=1;print(a,b,'initial row menu total,passes,empty row,against',*v)
 print('PASS: all',raw,'raw glue marks, represented by',len(K),'classes, exhausted;',ct,tot)
if __name__=='__main__':main()
