from itertools import combinations,product,permutations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json,subprocess,tempfile
pc=int.bit_count
s=lambda it:sum(1<<i for i in it)
blocks=[s(t)for t in combinations(range(9),4)]
def loc(x):return [i for i in range(x.bit_length())if x>>i&1]
def core(fs):return [m<<9 for m in fs]+[s(i for i,m in enumerate(fs) if m>>j&1)for j in range(9)]
def halves(A):
 out=[]
 for u,v in product(blocks,repeat=2):
  H=u|v<<9;D=[pc(H&m)for m in A];e=sum(D[i]for i in loc(u))
  if e not in [11,12] or any(t>2+((H>>i)&1)for i,t in enumerate(D)):continue
  M=s(i for i,t in enumerate(D) if not (H>>i&1) and not t)
  if e==11 and pc(M)>1 or e==12 and pc(M)!=2:continue
  out.append((H,M))
 return out
def compat(A,hm,kn):
 h,m=hm;k,n=kn
 if m&n:return []
 I=h&k;E=(1<<18)-1;HI=I&511;LO=I>>9; np=pc(HI);nn=pc(LO); b=np+nn
 if b==0 or b>4 or max(np,nn)>2:return []
 # support(H) restricted to native board *exact* so second old cap of shared same-shore pair must be present on both if truly common. Every w-neighbour of x_i need not be included in q_i, but square of double-occupied (two q_i) is global.
 for L,R in [(HI,LO<<9),(LO<<9,HI)]:
  if pc(L)==2:
   u,v=loc(L);caps=A[u]&A[v]
   if caps & (E^R):return []
   if any((A[i]&L)!=L for i in loc(R)):return []
 # possible agreement square on shared sites if t4 or 2x2. Compare actual incidence of I.
 issq=all((A[i]&I)==(LO<<9 if i<9 else HI) for i in loc(I))
 # in t=1,2, x-q-r is unit => all agreements between q,r inside x. if 2 same-sign agreement must give 4.
 T=[a for a in [1,2] if a<=b and (max(np,nn)<2 or b==4 and issq)]
 if issq:T.append(4)
 return T
Z=(1<<18)-1;P=511;N=Z^P
def singles(A,X,z):
 j0=[pc(A[j]&X)-4*((X>>j)&1) for j in range(18)]
 c=[max(0,b*z*(1 if j<9 else -1)) for j,b in enumerate(j0)]
 e=sum(pc(A[i]&X)for i in loc(X&P))
 assert sum(c[:9])==sum(c[9:])==16-e
 if e==12:hs=[0]
 else:
  hs=[s(l+r) for l in combinations([j for j in range(9) if c[j]],2) for r in combinations([j for j in range(9,18)if c[j]],2)]
 for h in hs:
  d=[u-((h>>j)&1) for j,u in enumerate(c)]
  if max(d)>1 or min(d)<0:continue
  l=[i for i in range(9)if d[i]];r=[i for i in range(9,18)if d[i]]
  for a in permutations(r):
   ps=[(1<<i)|(1<<j) for i,j in zip(l,a)]+([h] if h else [])
   if h and any(q&h==q for q in ps[:-1]):continue
   yield ps
@lru_cache(None)
def blocks4(e):
 rows=[a for a in range(16)if pc(a) in [2,3]];out=[]
 for g in product(rows,repeat=4):
  k=list(map(pc,g));t=[sum(q>>j&1 for q in g)for j in range(4)];want=[3,3,3,2 if e==11 else 3]
  if k!=want or t!=want:continue
  if any(pc(g[i]&g[j])>2 for i,j in combinations(range(4),2)):continue
  out.append(g)
 return out
def charts(A,X):
 e=sum(pc(A[i]&X)for i in loc(X&P));out=[]
 cp=list(singles(A,X,1));cn=list(singles(A,X,-1))
 for p,n in product(cp,cn):
  f=p+n
  K=A+[0]*8
  for i,mask in enumerate(f,18):
   K[i]=mask
   for j in loc(mask):K[j]|=1<<i
  if any(pc(K[i]&K[j])>2-((K[i]>>j)&1)for i,j in combinations(range(18),2)):continue
  for g in blocks4(e):
   S=K[:]
   for i,m in enumerate(g,18):
    S[i]|=m<<22
    for jj in loc(m):S[22+jj]|=1<<i
   if any(pc(S[i]&S[j])>2-((S[i]>>j)&1) for i in range(26) for j in range(min(i,26)) if i>=18):continue
   qpos=(X&P)|(15<<18);qneg=(X&N)|(15<<22);yp=(P^X&P)|(15<<22);yn=(N^X&N)|(15<<18)
   if any(any(pc(m&a)>hmax or pc(m&a)!=pc(m&b) for j,m in enumerate(S) if not (((a|b)>>j)&1))for a,b,hmax in [(P,N,3),(qpos,qneg,2),(yp,yn,3)]): continue
   if sum(pc(m&yp)==3 for j,m in enumerate(S)if not (yp|yn)>>j&1)>1:continue
   if any(S[u]>>v&1 for u,v in combinations([j for j,m in enumerate(S)if not(qpos|qneg)>>j&1 and pc(m&qpos)==2],2)):continue
   out.append([f,g])
 return out
def setups(A):
 labs=[s(t) for t in combinations(range(18),2)]
 need={m:2-(A[x]>>y&1)-pc(A[x]&A[y]) for m in labs for x,y in [loc(m)]}
 pairrow=[m for m in labs if m&N==0 and need[m]];paircol=[m for m in labs if m&P==0 and need[m]]
 def valid(m):
  if any(pc(A[i]&m)>2-(m>>i&1) for i in range(18)):return False
  return all(need[q] for q in labs if q&m==q)
 T=[a|b for a,b in product(pairrow,paircol) if valid(a|b)]
 V=[s(a+b) for a in combinations(range(9),3)for b in combinations(range(9,18),3)if valid(s(a+b))]
 ci={m:idx for idx,m in enumerate(labs)};dg=[need[m]for m in labs];targ=[ci[m]for m in pairrow]
 Q={m:tuple(ci[q]for q in labs if q&m==q)for m in T+V};tab={ci[r]:[m for m in T if (m&P)==r]for r in pairrow}
 return labs,dg,targ,T,V,Q,tab
def enum(dg,chosen,need3):
 used=chosen.copy();lo={}
 def rec():
  rem=[i for i in targ if dg[i]>0]
  if not rem:yield used;return
  ix=min(rem,key=lambda j:sum(all(dg[k]for k in Q[z]) and z>lo.get(j,0) for z in tab[j]))
  for m in tab[ix]:
   if m<=lo.get(ix,0) or m in used or not all(dg[k]for k in Q[m]) or any(pc(t&m)>2 for t in used):continue
   old=lo.get(ix,0);lo[ix]=m;used.add(m)
   for i in Q[m]:dg[i]-=1
   yield from rec()
   for i in Q[m]:dg[i]+=1
   used.remove(m);lo[ix]=old
 if not need3:yield from rec();return
 for h in V:
  if all(dg[k]for k in Q[h]) and all(pc(t&h)<=2 for t in used):
   used.add(h)
   for i in Q[h]:dg[i]-=1
   yield from rec()
   for i in Q[h]:dg[i]+=1
   used.remove(h)
def app(A,H,groups,high):
 ms=sorted(set(v for v in high));cap={s((i,j)):2-(A[i]>>j&1)-sum((q>>i&1)*(q>>j&1)for q in ms)for i in range(9)for j in range(9,18)}
 ext=ms+[m for m in cap for _ in range(cap[m])];ind={m:[1<<j for j,q in enumerate(ext)if q==m]for m in set(ext)}
 ch=[]
 for ix,g in enumerate(groups):
  out=set()
  for f in g:
   if not all(v in ind for v in f):continue
   for a in product(*(ind[x]for x in f)):
    out.add((sum(a[:4]),sum(a[4:])))
  ch.append(sorted(out))
 order=sorted(range(6),key=lambda i:len(ch[i]));H=[H[i]for i in order];ch=[ch[i]for i in order];memo={}
 def allowed(i,x,j,y):
  I=H[i]&H[j];pp=pc(I&P);nn=pc(I&N);u,v=x;a,b=y
  sp=pc(u&a);sn=pc(v&b);op=pc(u&b);on=pc(v&a);z=pp+nn+sp+sn-op-on
  if z not in (1,2,4) or max(op,on)>1:return False
  if z<=2 and sp+sn:return False
  if z==4 and (sp+pp!=2 or sn+nn!=2 or op+on or max(sp,sn)>1):return False
  return True
 edges={}
 for i,C in enumerate(ch):
  for j in range(i):
   mv=[]
   for y in ch[j]:mv.append(s(k for k,x in enumerate(C)if allowed(i,x,j,y)))
   edges[j,i]=mv
 def walk(used,cs):
  i=len(used)
  if i==6:return used
  for k in loc(cs[i]):
   _cs=cs[:]
   for j in range(i+1,6):
    _cs[j]&=edges[i,j][k]
    if not _cs[j]:break
   else:
    q=walk(used+[k],_cs)
    if q:return q
  return None
 C=[(1<<len(v))-1 for v in ch];res=walk([],C)
 return [len(c)for c in ch],res

with tempfile.TemporaryDirectory() as td:
 subprocess.run(['node',str(Path(__file__).resolve().parent/'cat18.cjs')],cwd=td,check=True)
 data=json.loads((Path(td)/'core18.json').read_text());assert len(data)==26
allcounts=Counter()
cases=[]
for k,fs in enumerate(data):
 A=core(fs);U=halves(A)
 def dfs(ch,front):
  allcounts[len(ch)]+=1
  if len(ch)==6:
   cases.append((k,A,[U[j][0] for j in ch]));return
  for j,i in enumerate(front):
   h=U[i][0]
   for a,b in combinations(ch,2):
    c=h&U[a][0]&U[b][0]
    if any(not (A[v]>>w&1)for v in loc(c&P)for w in loc(c&N)):break
   else:dfs(ch+[i],[b for b in front[j+1:]if compat(A,U[i],U[b])])
 dfs([],list(range(len(U))))
print('six-half front:',allcounts,flush=True)
assert [allcounts[k]for k in range(7)]==[26,148,336,301,115,20,2]
for ki,A,H in cases:
 families=[]
 for X in H:
  d={}
  for f,g in charts(A,X):
   v=tuple(m for m in f if pc(m)==4)
   assert len(v)==2 and f[3]==v[0] and f[7]==v[1]
   d.setdefault(v,set()).add(tuple(f))
  families.append(d)
 assert list(map(len,families))==[12]*6
 labs,base,targ,T,V,Q,tab=setups(A)
 cho=[]
 def first(pat,h,dg):
  if len(pat)==6:cho.append((pat,h,dg));return
  for pair in families[len(pat)]:
   g=dg[:];h1=h|set(pair)
   for x in h1-h:
    for ix in Q[x]:g[ix]-=1
   if min(g)>=0:first(pat+[pair],h1,g)
 first([],set(),base)
 assert len(cho)==288
 K={m:i for i,m in enumerate(labs)}
 hist=Counter();tried=0
 for z,ch,dg in cho:
  if any(pc(a&b)>2 for a,b in combinations(ch,2)):continue
  G=[f[p]for f,p in zip(families,z)]
  pat=[[tuple(K[w]for w in f if pc(w)==2)for f in g]for g in G]
  if not all(any(all(dg[t] for t in ix)for ix in pp)for pp in pat):continue
  for need3 in (0,1):
   for hs in enum(dg,ch,need3):
    hist[need3]+=1
    if not all(any(all(dg[t]for t in ix)for ix in pp)for pp in pat):continue
    choices,res=app(A,H,G,hs)
    assert res is None, (ki,H,z,hs,choices,res)
    tried+=1
 print('board',ki,'directions',H,'high tuples',len(cho),'height-completions',hist[0],hist[1],'named-list tests',tried,flush=True)
 assert (hist[0],hist[1],tried)==(629,0,104)
print('PASS: no six angle-ten partners; 2a10<=5N')
