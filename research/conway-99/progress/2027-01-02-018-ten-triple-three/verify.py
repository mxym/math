from collections import Counter,defaultdict
from itertools import combinations,product,permutations
from pathlib import Path
import json,subprocess,tempfile,hashlib,sys
here=Path(__file__).resolve().parent;deg=Path(sys.argv[1]).resolve();sup=Path(sys.argv[2]).resolve()
src=(deg/'verify.py').read_bytes();assert hashlib.sha256(src).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
exec(compile(src.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(deg/'verify.py'),'exec'))
hi=(sup/'height.py').read_bytes();assert hashlib.sha256(hi).hexdigest()=='b210830073810bb86be895eff696cc95a3df8ade6845c00479ecf3de6b813f76'
exec(compile(hi,str(sup/'height.py'),'exec'))
exec(compile((here/'local.py').read_text(),str(here/'local.py'),'exec'))
def matchings(A,T):
 ds=[2-((T>>j)&1)-pc(A[j]&T)for j in range(18)];assert min(ds)>=0 and sum(ds[:9])==sum(ds[9:])==3
 a=[i for i in range(9)for _ in range(ds[i])];b=[j for j in range(9,18)for _ in range(ds[j])]
 return sorted(set(tuple(sorted(s((i,j))for i,j in zip(a,bb)))for bb in permutations(b)))
def namecheck(A,H,sets,high,tp,B):
 # Identities of the three single neighbours of the known triple must be chosen simultaneously.
 caps={s((i,j)):2-(A[i]>>j&1)-sum((m>>i&1)*(m>>j&1)for m in high)for i in range(9)for j in range(9,18)}
 ext=sorted(high)+[m for m,n in caps.items()for _ in range(n)];ind={m:[(1<<j)for j,r in enumerate(ext)if r==m]for m in set(ext)}
 choices=[]
 for S in sets:
  cc=set()
  for f in S:
   if all(m in ind for m in f):
    for g in product(*(ind[m]for m in f)):cc.add((sum(g[:4]),sum(g[4:])))
  choices.append(cc)
 for gg in product(*(ind.get(m,[])for m in B)):
  if len(set(gg))<3:continue
  g=sum(gg);avail=[]
  for h,cs in zip(H,choices):
   p=pc(tp&h&P);n=pc(tp&h&N);avail.append([(a,b)for a,b in cs if p+pc(a&g)==n+pc(b&g)<=2 and 3-p+pc(b&g)<=3])
  order=sorted(range(len(H)),key=lambda i:len(avail[i]))
  def rec(j,L):
   if j==len(order):return True
   i=order[j]
   for a,b in avail[i]:
    for t,(u,v)in zip(order,L):
     m=H[i]&H[t];p=pc(m&P);n=pc(m&N);sp=pc(a&u);sn=pc(b&v);op=pc(a&v);on=pc(b&u);z=p+n+sp+sn-op-on
     if max(op,on)>1 or z not in (1,2,4) or z<=2 and sp+sn or z==4 and (sp+p!=2 or sn+n!=2 or op+on or max(sp,sn)>1):break
    else:
     if rec(j+1,L+[(a,b)]):return True
   return False
  if rec(0,[]):return True
 return False
with tempfile.TemporaryDirectory()as wd:
 subprocess.run(['node',str(deg/'cat18.cjs')],cwd=wd,check=True)
 data=json.loads((Path(wd)/'core18.json').read_text())
assert len(data)==26
ct=Counter()
for k,rr in enumerate(data):
 A=core(rr);U=halves(A);fam=[]
 def dfs(c,fr):
  if len(c)==4:fam.append(c);return
  for ix,j in enumerate(fr):
   if any(any(not (A[a]>>b&1)for a in loc(I&P)for b in loc(I&N))for u,v in combinations(c,2)for I in [U[j][0]&U[u][0]&U[v][0]]):continue
   dfs(c+[j],[z for z in fr[ix+1:]if compat(A,U[j],U[z])])
 dfs([],list(range(len(U))));ct['fans']+=len(fam)
 if not fam:continue
 labs,dg,targ,T,V,Q,tab=setups(A);raw={};want=set(j for L in fam for j in L);idx={m:i for i,m in enumerate(labs)};TT={m:set(Q[m])for m in T}
 for tp in V:
  if any(pc(A[j]&tp)!=1 for j in loc(tp)):continue
  d0=dg[:]
  for jj in Q[tp]:d0[jj]-=1
  need=dict(zip(labs,d0))
  for B in matchings(A,tp):
   if any(B.count(m)>need[m]for m in B):continue
   ok={i for i in want if test(A,U[i][0],tp,B,need)}
   use=[L for L in fam if set(L)<=ok];ct['single']+=len(use)
   if not use:continue
   oo=set(j for L in use for j in L);S={}
   for j in oo:
    X=U[j][0]
    if j not in raw:raw[j]=charts(A,X)
    maskok={v for v in {tuple(f)for f,g in raw[j]}if sat(A,X,v,tp,B)}
    S[j]={tuple(f)for f,g in raw[j]if tuple(f)in maskok and feasible(A,X,f,g,tp,B)}
   for L in use:
    if not all(S[j]for j in L):continue
    ct['joint']+=1;H=[U[j][0]for j in L];G=[]
    for j in L:
     g=defaultdict(set)
     for f in S[j]:g[tuple(m for m in f if pc(m)>2)].add(f)
     G.append(g)
    def walk(i,ch,dec,cc):
     if i<4:
      for hs,pats in G[i].items():
       new=set(hs)-ch
       if any(pc(a&b)>2 for a in new for b in ch)or any(pc(a&b)>2 for a,b in combinations(new,2)):continue
       d=dec[:]
       for m in new:
        for r in Q[m]:d[r]-=1
       if min(d)<0:continue
       ccs=cc+[pats]
       if any(not any(all(d[idx[m]] for m in f if pc(m)==2)for f in row)for row in ccs):continue
       walk(i+1,ch|new,d,ccs)
      return
     ct['partial']+=1
     for hs in enum(dec,ch,False):
      ct['deck']+=1
      if any(not any(all(dec[idx[m]]for m in f if pc(m)==2)for f in row)for row in cc):continue
      ct['viable']+=1
      assert not namecheck(A,H,cc,hs,tp,B)
    walk(0,{tp},d0,[])
 print('board',k,'cumulative',dict(ct),flush=True)
assert [ct[j]for j in ['fans','single','joint','partial','deck','viable']]==[115,30,14,12,56,2]
print('PASS: degree at a height-three 018 is at most three',dict(ct))
