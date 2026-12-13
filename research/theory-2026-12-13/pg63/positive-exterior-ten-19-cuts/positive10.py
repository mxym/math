"""The positive exterior W10 residue space and mandatory full sections."""
from frames import *
from math import prod as mul
from itertools import combinations_with_replacement as comb
import sys
assert __debug__
g,m=1,4601685028
X=rebuild(g,m)
W,V,Z=incidence(X)
z,=Z
assert z not in X and len(W)==10 and len(V)==105 and all(dot(v,z)for v in V)
assert all(sum(x[i]*x[j]for x in X)%3==a*b%3 for i,a in enumerate(z)for j,b in enumerate(z))
h=[sum(not dot(p,x)for x in X)for p in P]
assert Counter(h)=={6:6,9:30,10:21,15:102,16:90,18:105,19:10}
iP={p:i for i,p in enumerate(P)}
A=[iP[v]for v in W+V]
def polys(deg,rhs):
 ex=[d for d in product(range(3),repeat=6)if sum(d)in deg]
 def row(p):return [mul(x**u for x,u in zip(p,d))%3 for d in ex]
 L=[row(P[i])+[rhs]for i in A];n=len(ex)
 piv=[]
 for j in range(n):
  t=len(piv)
  k=next((k for k in range(t,len(L))if L[k][j]),None)
  if k==None:continue
  L[t],L[k]=L[k],L[t]
  L[t]=list(sc(L[t][j],L[t]))
  for k in range(len(L)):
   if k!=t and L[k][j]:L[k]=list(vadd(L[k],L[t],-L[k][j]))
  piv.append(j)
 assert not any(any(x)for x in L[len(piv):])
 free=[j for j in range(n)if j not in piv]
 print('RANK',deg,n,len(piv),free)
 V=[]
 for j in [-1]+free:
  c=[int(i==j)for i in range(n)]
  for r,k in enumerate(piv):c[k]=L[r][-1]if j<0 else -L[r][j]%3
  v=tuple((dot(row(p),c)-(rhs if j<0 else 0))%3 for p in P)
  assert all(not v[i]for i in A)
  V.append(v)
 return V
def pencil(p):
 links=[]
 for j,q in enumerate(P):
  if q==p:continue
  c=(iP[p],j,iP[norm(vadd(p,q))],iP[norm(vadd(p,q,-1))])
  if j!=min(c[1:]):continue
  s=sum(h[i]for i in c)-46;assert s%3==0 and 0<=s//3<=8
  links.append((j,c,s//3))
 assert len(links)==121
 return links
def visit(G):
 if len(G)==1:yield G[0];return
 J=G[-1]
 for x in visit(G[:-1]):
  yield x;yield vadd(x,J);yield vadd(x,J,-1)
def run():
 R=inputs()
 assert [k for k,r in R.items()if len(r[1])==10]==[(g,m)]
 assert R[g,m]==(X,W,V,Z)
 assert all(not dot(P[j],z)for j,k in enumerate(h)if k in (10,16,19))
 assert all(dot(P[j],z)for j,k in enumerate(h)if k not in (10,16,19))
 print('Z',z,'cuts',sorted(Counter(h).items()))
 T=[(a,b,c,(24-a)//3%3)for a,b,c in comb(range(0,31,3),3)if a+b+c==72 and (b-a)%9==(c-b)%9==0]
 assert {d for d in T if d[3]==1}=={(12,30,30,1),(21,21,30,1)}
 assert {d for d in T if not d[3]}=={(24,24,24,0)}
 print('TRIPLES16',T)
 O=polys((1,3),0);E=polys((2,4),1)
 assert len(O)==1 and len(E)==11
 # Serialize a particular rho and the ten homogeneous changes.
 raw=(''.join(''.join(map(str,x))+'\n'for x in E)).encode()
 if Path('space.txt').exists():assert Path('space.txt').read_bytes()==raw
 else:Path('space.txt').write_bytes(raw)
 print('BASIS',sha256(raw).hexdigest())
 lines=sorted(c[1:]for i,v in enumerate(h)if v==19 for j,c,s in pencil(P[i])if all(h[k]==16 for k in c[1:]))
 assert len(lines)==len(set(tuple(sorted(t))for t in lines))==120
 through=[i for i,v in enumerate(h)if v==16]
 M={i:[(c,s)for q,c,s in pencil(P[i])if not dot(P[q],z)]for i in through}
 assert all(len(rows)==40 for rows in M.values())
 N=Counter();witness=[];sample=None;codes=[]
 print('LINES',len(lines),'STARS',len(M))
 for j,r in enumerate(visit(E)):
  for line_id,(a,b,c)in enumerate(lines):
   if r[a]+r[b]+r[c]==2 and max(r[a],r[b],r[c])==1:
    N['two46']+=1;codes.append(line_id)
    if sample is None:sample=(j,(a,b,c),(r[a],r[b],r[c]))
    break
  else:
   codes.append(255)
   i=next(k for k in through if r[k]==1)
   for c,s in M[i]:
    k4=(s+8-sum(r[k]for k in c))%3
    if k4!=1:
     N['residue'+str(k4)]+=1
     witness.append([j,c,s,[r[k]for k in c],k4]);break
   else:raise AssertionError(('surviving rho',j))
 print('EXAMPLES',sample,witness[0])
 raw=(json.dumps(witness,separators=(',',':'))+'\n').encode()
 if Path('residue.json').exists():assert Path('residue.json').read_bytes()==raw
 else:Path('residue.json').write_bytes(raw)
 print('RESIDUES',sha256(raw).hexdigest())
 raw=bytes(codes)
 assert len(raw)==59049 and raw.count(255)==360
 if Path('lines.bin').exists():assert Path('lines.bin').read_bytes()==raw
 else:Path('lines.bin').write_bytes(raw)
 print('LINES.BIN',sha256(raw).hexdigest())
 assert sum(N.values())==59049 and N['two46']==58689 and len(witness)==360
 print('TOTAL',sum(N.values()),sorted(N.items()))
 print('PASS')
if __name__=='__main__':run()
