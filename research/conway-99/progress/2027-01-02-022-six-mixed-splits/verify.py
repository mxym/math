from itertools import combinations,combinations_with_replacement,permutations
from functools import lru_cache
from collections import Counter,defaultdict
PC=int.bit_count
B=(43,86,89,101,149,172,178,202)
A=[sum(((r>>i)&1)<<(8+j)for j,r in enumerate(B))for i in range(8)]+list(B)
Q=[(A[i]&A[j])|(1<<i)|(1<<j)for i,j in combinations(range(8),2)if PC(A[i]&A[j])==2]
assert len(Q)==20
def root(s):
 o={}
 m=7;E1=6-2*s
 for slots in combinations(range(16),10):
  h=sum(1<<j for j in slots);P=h&255
  b=[i for i in slots if i<8]; sgn=[i<8 for i in slots]
  sq=[q for q in Q if q&h==q]
  for k in range(3,min(6,len(sq))+1):
   for z in combinations(sq,k):
    allow=[x for x in z if all(PC(x&y)<=1 for y in z if x!=y)]
    for rep in combinations(allow,6-k):
     Z=z+rep
     pres=[sum(((q>>j)&1)<<i for i,q in enumerate(Z))for j in slots]
     gap=sum((x.bit_count()-2)*(x.bit_count()-3)//2 for x in pres)
     if gap>E1:continue
     p=[x for x,a in zip(pres,sgn)if a];n=[x for x,a in zip(pres,sgn)if not a]
     key0=(tuple(sorted(p)),tuple(sorted(n)));fp=tuple(sorted([tuple(sorted(x.bit_count()for x in p)),tuple(sorted(x.bit_count()for x in n))]))
     if fp not in o:o[fp]={}
     if key0 in o[fp]:continue
     # all root graph automorphisms can be ignored: instead group data incidence up to permuting six other parents and simultaneous bank swap
     names=o[fp];T=set()
     for perm in permutations(range(6)):
      tr=lambda x:sum(((x>>j)&1)<<i for i,j in enumerate(perm))
      ep,en=tuple(sorted(tr(x)for x in p)),tuple(sorted(tr(x)for x in n));T.add((ep,en));T.add((en,ep))
     a=min(T);names.update({t:a for t in T})
 return sorted(set(y for v in o.values()for y in v.values()))
from itertools import permutations
E=list(combinations(range(6),2));T=[(1<<i)|(1<<j)for i,j in E]
@lru_cache(None)
def complete(t,q,gap):
 # sorted anonymous blocks of a 6-point incidence design, full pair marginal t (each 0/1/2)
 if min(t)<0:return ()
 allowed=[x for x in range(1<<6)if (PC(x)-3)*(PC(x)-4)//2<=gap]
 qs=[tuple(i for i,p in enumerate(T)if p&x==p)for x in range(64)]
 if not any(t):return tuple(tuple(Z)for Z in combinations_with_replacement([x for x in allowed if PC(x)<=1],q)if sum((PC(x)-3)*(PC(x)-4)//2 for x in Z)<=gap)
 out=set()
 def fill(t,S,q,g,left):
  if not q:
   if not any(t):out.add(tuple(sorted(S)))
   return
  rem=[i for i in range(15)if t[i]]
  if not rem:
   for Z in combinations_with_replacement([x for x in left if PC(x)<=1],q):
    if sum((PC(x)-3)*(PC(x)-4)//2 for x in Z)<=g:out.add(tuple(sorted(S+list(Z))))
   return
  ls=[(i,[x for x in left if (x&T[i])==T[i] and (PC(x)-3)*(PC(x)-4)//2<=g and all(t[z] for z in qs[x])])for i in rem];i,opts=min(ls,key=lambda it:len(it[1]))
  if not opts:return
  # choose all remaining blocks covering fixed outstanding pair i, then remove its options.
  for Z in combinations_with_replacement(opts,t[i]):
   tt=t[:];gg=g
   for x in Z:
    gg-=(PC(x)-3)*(PC(x)-4)//2
    for j in qs[x]:tt[j]-=1
   if gg<0 or min(tt)<0 or len(Z)>q:continue
   fill(tt,S+list(Z),q-len(Z),gg,[x for x in left if (x&T[i])!=T[i]])
 fill(list(t),[],q,gap,allowed);return tuple(out)
def tests(s,step=0):
 Rt=root(s);print('root',s,len(Rt),flush=True);counts=Counter();full=[]
 for z,(p,n)in enumerate(Rt):
  cost=sum((PC(x)-2)*(PC(x)-3)//2 for x in p+n);g=6-2*s-cost
  cp=[[sum((b&t)==t for b in O)for t in T]for O in (p,n)]
  for th in combinations(range(15),s):
   totals=[2-int(i in th)for i in range(15)]
   ts=[tuple(a-b for a,b in zip(totals,cv))for cv in cp]
   if any(min(t)<0 for t in ts):continue
   c1=complete(ts[0],11-len(p),g);c2=complete(ts[1],11-len(n),g)
   counts['shore']+=bool(c1 and c2)
   if not c1 or not c2:continue
   def sig(C):return tuple(sum((b>>i)&1 for b in C)for i in range(6))
   gr=defaultdict(list)
   for bb in c2:gr[sig(bb)].append(bb)
   for pp in c1:
    for mm in gr.get(tuple(6-x for x in sig(pp)),[]):
     # every parent hits 10 marks, 4 in root and 6 beyond
     if sum((PC(x)-3)*(PC(x)-4)//2 for x in pp+mm)!=g:continue
     counts['joint']+=1
     full.append((p,n,pp,mm,th))

 print('end',s,counts,flush=True);return full
def emit(p,n,pp,mm,th):
 X=[v|64 for v in p]+list(pp)+[v|64 for v in n]+list(mm)
 R={E[j]for j in th}
 C=[sum(1<<j for j,a in enumerate(X)if a>>i&1)for i in range(7)]
 assert all(PC(x)==10 for x in C)
 R={e for e in combinations(range(7),2)if PC(C[e[0]]&C[e[1]])==2}
 assert len(R)==len(th);must=[0]*22
 for i,j in combinations(range(7),2):
  h=C[i]&C[j];a=h&2047;b=h>>11;assert PC(a)==PC(b)==(1 if(i,j)in R else 2)
  if(i,j)in R:continue
  for aa in range(11):
   if a>>aa&1:must[aa]|=b<<11
   if b>>aa&1:must[aa+11]|=a
 return X,C,R,must

for s,limit in enumerate((28,4,0,0)):
  cs=tests(s);assert len(cs)==limit
  for C in cs:
    X,parents,R,must=emit(*C)
    assert any(PC(must[i]&must[j])>2-int((must[i]>>j)&1) for i in range(22)for j in range(i))
print('PASS: seven parents impossible; 28+4+0+0 named shore completions, all rejected by mandatory physical square edges.')
