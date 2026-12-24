# The pure rank-38 337 floor is strictly greater than 89,680
Zhang, Yongxian, 2026-12-24.

**Result.** If the actual graph-wide shells N016,N018,N026 are all absent, then B=G337>=89681. This excludes the entire former lowest B layer, not the entire pure face or rank. No assumption about negative triangles, absence of other shells, or automorphisms. The numeric exploratory 792-count for native 028 and any induced-matching theorem are **unnecessary**.

**Physical inputs and first exact price.** Use the two unconditional published demand planes at 0d2dc6ee9797ffe7a2bf2a9b9977d1030c05e839 and 83ae52c521ba55bd627c018efae6ff2755c99b27. Since D,W1,H-F>=0, these already give B>=89680, and if B=89680 then G222=G014=G335=0 and G123=99 (only the d_x). Absent G228 is not needed in the rest of the proof. These are ordinary graph-wide physical G counts. The symbol C339 below, in contrast, denotes the **actual class-zero native** population, not the extension average W339.
The 45-term exact price in the checker, retaining only what is necessary and imposing G123=99 on the pure face, gives B>=179359/2 + 2(C339-231). In the unreduced identity the G123-99 coefficient on the right is -9577976650691753/18110098258560; it drops out on this layer. This gives C339<232. The 231 distinct triples T of vertices making triangles have native triangle fields D_T=sum_(x in T) d_x, where d_x=(3I-A)e_x. Triangle sites have value +1, the 36 disjoint external neighbors are -1, the remaining 60 sites are 0. Thus C339=231 and **these are all** native charge-three/cost-39 fields, not all graph-wide 339 fields. All G123=99 are the 99 actual d_x, so the native ones are also precisely those literal fields. Native charge-zero/cost-28 is now unit: at a +2 site x, d_x-f is a native cost-23 field, hence some d_y; but ||d_x-d_y||^2 is 0,42, or 56, never 28. Negate for the negative side. For |coordinate|>=3 the same translation after negation gives cost 28+23-14|coordinate|<11, below the absolute sum of a charge-one integral field. This proves unit028 without specifying its population or the shore edges. The other native inputs in the reduction are absence of native 014 and 222; here their graph-wide counts already vanish.

**Physical native recipes: what every one of the 19 rows counts.** Follow the canonical station labels and exact integer translation law of the published rank-38 colored fan. Independently enumerate native (isotropic) charge/cost histograms of all 99 stations using sum=-11a, square norm=t and admissible coordinate values. A literal charge-1 cost-23 has histogram (one +3, fourteen -1, eighty-four 0). A literal cost-39 triangle has (three +1, thirty-six -1, sixty 0). Its positive, negative and zero sites see respectively (2,12),(1,3),(0,6) positive/negative neighbors, by the preceding triangle description and the eigen-equation. A pure native 028 has fourteen of each sign. No assumption is made on its same-sign edge degrees. Native station shifts f+n d_x (n=±1,±2), the charge representative fold using the all-ones vector, and negation stay in the native class; the charge/cost discriminant modulo seven is invariant. If such a shifted histogram is impossible in a charted shell, the putative local color vector cannot occur. A field profile is removed only when one of its occupied root values has no remaining colored neighborhood. This exact process gives 319,109,96,66,66 surviving native profiles after unary pruning and four arc steps; no finite graph realization is assumed. Ignoring uncharted translated shells is conservative. The checker uses only the shipped admissible-value/physical atom label table from the original public fan archive, and recomputes canonical pairs/triples by exact rational arithmetic. It does not execute upstream code.

For any distinct marked ordered pair x,y of edge bit e and colors i,j, its number of remaining sites of color k is bounded by the smallest/largest remaining profile count n_k-[i=k]-[j=k]. Restricting to neighbors of x gives u_k-e[j=k], with the neighborhood profile also required to contain y on its correct near/far side. Splitting the third site by its adjacency to x,y maps these integral bounds to raw three-site atoms with coefficients (2-e,12,12,71+e). A structurally absent pair gives an exact zero pair row. These three prescriptions are exactly the ten positive and nine zero native station rows used: their full labels, all ordered color/adjacency choices, all 4066 canonical source labels and sparse row-by-row coefficients are checked in the supplied script. In particular these are physical assertions about the *native* C-sector, not W/E-sector assumptions. The verifier regenerates every one of the 19 sparse recipes with no LP solver and no floating arithmetic.

**Contradiction.** The 90-term second price, under those native geometry restrictions, gives
```
133(G222+G014+G335)+536G016+246G018+16N026
 >= 11724 +82(2772-G121)+459(G222-G014).
```
It is a nonnegative-row sum after dropping additional positive terms. In particular the pure lowest layer would require simultaneously 0>=11724 and the basic nonnegative cap gaps. This eliminates B=89680. No entire rank is excluded. The low C028 numeric diagnostic is deliberately omitted.

**Reproduction.** Run `python -I verify.py DIR RANK38_COLORED_NEIGHBORHOOD_FAN_REPLAY.tar.gz`. DIR holds the original atlas.json.gz/unres.json.gz. The third input is `research/conway-99/progress/2026-12-21-rank38-colored-neighborhood-fan/replay.tar.gz` (SHA256 12e018399f4071a61aaa7509efc87fe4c43d2ba47352a7811413fc03ec34e89f). Python standard library only. The source 45-term identity has 36 positive and 9 signed rows. The second uses 54 positive, 35 signed rows and a strictly positive constant. All 138 coordinates and source hashes checked. Both older unconditional price scripts can be rerun independently from their cited immutable commits. Tested with isolated Python and the original three archives; all native regenerations and both rational prices passed.

```python
"""Exact universal rank-38 joint shell surplus; run with original atlas/unres directory. Standard library."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import gzip,json,hashlib,sys
assert __debug__
p=Path(sys.argv[1])
def fetch(s,sha):
 d=gzip.decompress((p/s).read_bytes());assert hashlib.sha256(d).hexdigest()==sha;return json.loads(d)
a=fetch("atlas.json.gz","a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459")
b=fetch("unres.json.gz","cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7")
nt=a["native"];ie=dict(a["ie"]); assert len(ie)==len(a["ie"]) and all(v['name'].startswith('GLOBAL-')for v in b)
@lru_cache(None)
def c(x):return F(x) if x else F(0)
def vec(r):return tuple(c(t)for t in r)
zero=(F(0),)*138
def lin(terms):
 out=list(zero)
 for v,r in terms:
  assert len(r)==138
  if v:
   for i,t in enumerate(r):
    if t:out[i]+=F(v)*c(t)
 return tuple(out)
one=vec(nt['_o']);assert one==(0,)*137+(1,)
def G(k):return vec(nt["G"+k])
assert G('121')==lin([(344,nt['U121'])])
assert G('020')==lin([(F(99*344,10),ie["nonneg('W', (0, 20, -1))"])])
assert G('226')==lin([(F(99*344,2),ie["nonneg('W', (-2, 26, -1))"])])
assert G('444')==lin([(F(99*344,55),ie["nonneg('W', (-4, 44, 0))"])])
E=lin([(693*344,ie['atom474'])]);D=lin([(2772,one),(-1,G('121'))]);Dnew=lin([(3,G('024')),(-1,E),(-1,G('121')),(1386,one)])
def read(k):
 if isinstance(k,list):
  j,t,i=k;lab,d,w=b[j][t][i];assert lab[0]=='color' and(t=='e' or (t=='i' and F(w)>0))
  return lin([(F(v),ie['atom'+u])for u,v in d.items()])
 if k=='fanH':return lin([(1,G('222')),(-1,G('014'))])
 if k=='pure26':return lin([(344,nt['U026'])])
 if k in ('pure16','pure18'):return G('0'+k[-2:])
 if k=='double121':return Dnew
 if k=='121cap':return D
 assert k.startswith(('atom','nonneg(','compat(','mark(('))
 return vec(ie[k])

W1=lin([(3,G('024')),(-1,E),(-6,G('121')),(8316,one)])
physical={'D':D,'W1':W1,'HF':lin([(1,G('222')),(-1,G('014'))]),'e16':G('016'),'e18':G('018'),'e26':lin([(344,nt['U026'])])}

import tarfile,io
priv=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(priv).hexdigest()=='12e018399f4071a61aaa7509efc87fe4c43d2ba47352a7811413fc03ec34e89f'
archive=tarfile.open(fileobj=io.BytesIO(priv));tab=archive.extractfile('./shells.json.gz').read()
def rd(name):assert name=='shells.json.gz';return tab
def geometry(rd):
 from pathlib import Path
 from fractions import Fraction as F
 import sys,json,gzip,collections,math,itertools
 from functools import lru_cache
 
 from functools import cache
 root=Path('.')
 meta=json.loads(gzip.decompress(rd('shells.json.gz')));V={tuple(k):y for k,y in meta['V']};full=meta['raw']
 ids={(q,s,tuple(z)):i for i,d in enumerate(full)if isinstance(d,list)for q,s,z in (d,)}
 iso=lambda a,t:(9*t-11*a*a)%7==0
 V={k:v for k,v in V.items()if iso(*k)}
 miss=set()
 R=[];L=[]
 pr=list(itertools.permutations(range(3)))
 @cache
 def invG(key):
  n=len(key);U=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(key)]
  for j in range(n):
   h=next(i for i in range(j,n)if U[i][j]);U[j],U[h]=U[h],U[j];d=U[j][j];U[j]=[x/d for x in U[j]]
   for i in range(n):
    if i!=j:
     d=U[i][j];U[i]=[a-d*b for a,b in zip(U[i],U[j])]
  out=[row[n:] for row in U];den=math.lcm(*(x.denominator for row in out for x in row));return den,[[int(den*x) for x in row]for row in out]
 def floorinv(matrix,pt):
  d,rows=invG(tuple(tuple(z)for z in matrix));return tuple(-(sum(x*y for x,y in zip(row,pt))//d)for row in rows)
 @cache
 def sw2(e,a,i,j):
  c,d,h=floorinv([[1,1,-9],[3,-e,1],[-e,3,1]],(a,i,j));A=a+c+d
  dt=23*(c*c+d*d)+2*c*(7*i+2*a)+2*d*(7*j+2*a)+2*c*d*(2-7*e)
  return A-9*h,dt-22*A*h+99*h*h,i+3*c-e*d+h,j+3*d-e*c+h
 @cache
 def can2(e,a,tt,i,j):
  z=min(sw2(e,s*a,*ij)for s in (1,-1)for ij in ((s*i,s*j),(s*j,s*i)));return (z[0],z[1]+tt,*z[2:])
 E0=[((0,0,0),(0,0,0),(0,0,0)),((0,1,0),(1,0,0),(0,0,0)),((0,1,0),(1,0,1),(0,1,0)),((0,1,1),(1,0,1),(1,1,0))]
 class Chart:
  def __init__(self,type):
   E=self.E=E0[type];self.aut=[p for p in pr if all(E[i][j]==E[p[i]][p[j]]for i in range(3)for j in range(3))]
   self.G=[[1,1,1,-9]]+[[3 if i==j else -E[i][j]for j in range(3)]+[1]for i in range(3)]
  @cache
  def norm(self,a,k):
   E=self.E;*n,h=floorinv(self.G,(a,*k));A=a+sum(n)
   dt=23*sum(x*x for x in n)+2*sum(n[i]*(7*k[i]+2*a)for i in range(3))+2*sum(n[i]*n[j]*(2-7*E[i][j])for i,j in itertools.combinations(range(3),2))
   return A-9*h,dt-22*A*h+99*h*h,*(k[i]+3*n[i]-sum(E[i][j]*n[j]for j in range(3))+h for i in range(3))
  @cache
  def canon(self,a,tt,k):
   z=min(self.norm(s*a,tuple(s*k[i]for i in p))for s in(-1,1)for p in self.aut);return (z[0],z[1]+tt,*z[2:])
 cs=[Chart(q)for q in range(4)]
 t={'can2':can2}
 def profiles(at,V0):
  a,t=at;pro=[];ex=[v for v in V0 if abs(v)>1];vr=set(V0)
  def rec(j,s,c,x):
   if j<len(ex):
    v=ex[j]
    for k in range((t-c)//(v*v)+1):rec(j+1,s+k*v,c+k*v*v,x+[k])
    return
   pp=t-c-11*a-s
   if pp%2:return
   p=pp//2;n=t-c-p;w=99-sum(x)-p-n
   if min(p,n,w)<0:return
   d={**dict(zip(ex,x)),1:p,-1:n,0:w}
   if any(k not in vr for k,q in d.items()if q):return
   typ=100*a+t
   if typ in miss and not any(x):return
   if typ in {14,16,18,20,24,121,226,228,230,337}and any(x):return
   if typ in {125,127,26}and any(x):
    if typ==26 and (121 in miss or any(q>1 for q in x)):return
    if typ in {125,127}:
     if sum(x)!=1:return
     if d.get(2)and (16 if typ==125 else 18)in miss:return
     if d.get(-2)and(typ==125 or 226 in miss):return
   pro.append(tuple(d.get(i,0)for i in V0))
  rec(0,0,0,[]);return pro
 pro={k:profiles(k,v)for k,v in V.items()}
 for k in [(0,14),(2,22)]:pro[k]=[]
 for k in [(3,39),(0,28)]:
  vals={1:3,0:60,-1:36}if k==(3,39)else{1:14,0:71,-1:14}
  pro[k]=[tuple(vals.get(z,0) for z in V[k])]
 pro[(1,23)]=[tuple({3:1,0:84,-1:14}.get(v,0) for v in V[1,23])]
 # An admissible physical coordinate must still appear at its translated station in every known target shell.
 def unary():
  dels=[]
  for (a,t0),ps in pro.items():
   arr=V[a,t0];good=[]
   for i in arr:
    valid=True
    for n in(-2,-1,1,2):
     a0=a+n;h=(a0+4)//9;aa=a0-9*h;tt=t0+23*n*n+2*n*(7*i+2*a)-22*a0*h+99*h*h;j=(i+3*n+h)*(1 if aa>=0 else -1);kk=(abs(aa),tt)
     if kk not in pro:continue
     vv=V[kk]
     if j not in vv or not any(x[vv.index(j)]for x in pro[kk]):valid=False;break
    if valid:good.append(i)
   y=[x for x in ps if all(i in good or not v for i,v in zip(arr,x))]
   if len(y)!=len(ps):dels.append(((a,t0),y))
  for k,y in dels:pro[k]=y
  return len(dels)
 while unary():pass
 from functools import cache
 def fieldarcs():
  hist=[sum(map(len,pro.values()))]
  @cache
  def neigh(at,x,i):
   vs=tuple(V[at]);a,t=at
   cap=[c-int(k==i)for c,k in zip(x,vs)];out=[];cur=[]
   def go(d,left,tar):
    if d==len(vs):
     if not left and not tar:out.append(tuple(cur))
     return
    if tar<left*vs[d]or tar>left*vs[-1]:return
    for n in range(min(left,cap[d])+1):
     cur.append(n);go(d+1,left-n,tar-n*vs[d]);cur.pop()
   go(0,14,-4*i-2*a)
   if at==(3,39):
    score={1:(2,12),-1:(1,3),0:(0,6)}[i]
    out=[u for u in out if (u[vs.index(1)],u[vs.index(-1)])==score]
   
   return tuple(out)
  @cache
  def target(at,x,i,u):
   a,t=at;vs=V[at];tt=[]
   for n in (-2,-1,1,2):
    a0=a+n;h=(a0+4)//9;aa=a0-9*h;t0=t+23*n*n+2*n*(7*i+2*a)-22*a0*h+99*h*h
    kk=(abs(aa),t0)
    if kk not in pro:continue
    sg=1 if aa>=0 else -1
    D=collections.Counter()
    for j,q,v in zip(vs,x,u):
     D[sg*(j+h)] +=q-v-(j==i);D[sg*(j-n+h)] +=v
    D[sg*(i+3*n+h)]+=1
    if any(c and k not in V[kk]for k,c in D.items()):return None
    tt.append((kk,tuple(D[j]for j in V[kk])))
   return tt
  active={k:set(ps)for k,ps in pro.items()}
  while True:
   new={};xys={};los=0
   for k,pp in active.items():
    rem=set()
    for x in pp:
     G={}
     for i,n in zip(V[k],x):
      if not n:continue
      G[i]=[u for u in neigh(k,x,i)if (res:=target(k,x,i,u)) is not None and all(targ in active[tk]for tk,targ in res)]
      if not G[i]:break
     else:
      rem.add(x);xys[k,x]=G
    new[k]=rem;los+=len(pp)-len(rem)
   active=new;hist.append(hist[-1]-los)
   if not los:break
  for k in active:pro[k]=sorted(active[k])
  print('neighbor arc pass',hist,flush=True);return xys
 Xys=fieldarcs()
 
 
 from functools import cache
 @cache
 def pair(e,sec,at,i,j):return ids.get((e,sec,t['can2'](e,*at,i,j)),-1)
 @cache
 def triple(e,b,c,sec,at,i,j,k):
  typ=e+b+c;E=cs[typ].E;pe=next(p for p in pr if (E[p[0]][p[1]],E[p[0]][p[2]],E[p[1]][p[2]])==(e,b,c));u=[None]*3;u[pe[0]],u[pe[1]],u[pe[2]]=i,j,k;return ids.get(('T'+str(typ),sec,cs[typ].canon(*at,tuple(u))),-1)
 def put(kind,nm,ls):
  d=collections.Counter()
  for i,v in ls:
   if i>=0:d[i]+=v
  d={i:v for i,v in d.items()if v}
  if d:(R if kind=='eq'else L).append((nm,d))
 for at,vs in V.items():
  ps=pro[at];order={v:i for i,v in enumerate(vs)}
  for sec in (['C'] if iso(*at) else []):
   pack=[('W',1),('C',-1)]if sec=='E'else[(sec,1)]
   for e in range(2):
    for i,j in itertools.combinations_with_replacement(vs,2):
     if i>j:continue
     c=collections.Counter((i,j));pps=[x for x in ps if all(x[order[v]]>=m for v,m in c.items())];pd=[(pair(e,s,at,i,j),w)for s,w in pack]
     if not pps:put('eq',('abs',at,sec,e,i,j),pd);continue
     for k in vs:
      U=[x[order[k]]-c[k]for x in pps];lo,hi=min(U),max(U)
      ts=[(triple(e,b,c,s,at,i,j,k),w*(2-e if b and c else 12 if b or c else 71+e))for b,c in itertools.product(range(2),repeat=2)for s,w in pack]
      nm=(at,sec,e,i,j,k)
      if lo==hi:put('eq',nm,ts+[(ii,-lo*w)for ii,w in pd])
      else:
       if lo:put('ineq',('lo',*nm),ts+[(ii,-lo*w)for ii,w in pd])
       put('ineq',('hi',*nm),[(ii,-w)for ii,w in ts]+[(ii,hi*w)for ii,w in pd])
 # Neighbors of each fixed endpoint. No order reduction across the distinguished endpoint.
 for at,vs in V.items():
  for sec in (['C'] if iso(*at) else []):
   pack=[('W',1),('C',-1)]if sec=='E'else[(sec,1)]
   for e,i,j in itertools.product(range(2),vs,vs):
    i0,j0=vs.index(i),vs.index(j)
    pp=[(x,u)for x in pro[at] if x[i0] for u in Xys[at,x][i] if (u[j0] if e else x[j0]-(j==i)-u[j0])]
    pd=[(pair(e,s,at,i,j),w)for s,w in pack]
    nm=('nei',at,sec,e,i,j)
    if not pp:put('eq',nm,pd);continue
    for k0,k in enumerate(vs):
     U=[u[k0]-e*int(k==j)for x,u in pp];lo,hi=min(U),max(U)
     ts=[(triple(e,1,c,s,at,i,j,k),w*(2-e if c else 12))for c in range(2)for s,w in pack]
     if lo==hi:put('eq',(*nm,k),ts+[(ii,-lo*w)for ii,w in pd])
     else:
      if lo:put('ineq',('lo',*nm,k),ts+[(ii,-lo*w)for ii,w in pd])
      put('ineq',('hi',*nm,k),[(ii,-w)for ii,w in ts]+[(ii,hi*w)for ii,w in pd])
 
 
 return {'z'+('i'if typ=='L'else 'e')+repr(k):{str(j):v for j,v in row.items()}for typ,rows in [('L',L),('R',R)] for k,row in rows}

physical['only123']=lin([(1,G('123')),(-99,one)])
price1=json.loads(r'''[["compat(-2, 22, 0)","4048299/1120"],["compat(-1, 23, 1)","471054538631947129/444259264640"],["compat(0, 14, -1)","62922740334725693813/62196297049600"],["mark((2, 36), 0)","7/144"],["mark((3, 39), 0)","941/960"],["nonneg('W', (-3, 35, 1))","80883/136"],["nonneg('W', (-2, 28, -1))","78045/4"],["nonneg('C', (-4, 46, 2))","626821057863/3266612240"],["atom26","32771877/3200"],["atom27","689861711/6533224480"],["atom29","95317236707/2368293874"],["atom112","32771877/1600"],["atom256","72483850593/3266612240"],["atom474","9933/4"],["atom1020","53285571/3200"],["atom1021","640340235689/37892701984"],["atom1140","192339/3520"],["atom1141","192339/1760"],["atom1145","118484612631/3266612240"],["atom1147","355453837893/6533224480"],["atom1202","640340235689/18946350992"],["atom1309","46363544073/653322448"],["atom1313","196493115357/1633306120"],["atom1352","53285571/1600"],["atom2246","15454514691/1633306120"],["atom2470","8127/880"],["atom2622","1265868599149/94731754960"],["atom2623","750501/400"],["atom2624","142683901899/23682938740"],["atom2674","689861711/3266612240"],["atom2834","2251503/1600"],["atom3494","1357841331/408326530"],["atom3554","798120477/816653060"],["atom3711","689861711/4899918360"],["D","73/16"],["W1","1/96"],[[0,"e",3],"-134747613/653322448"],[[0,"e",34],"-2076495267/3266612240"],[[0,"e",43],"-231489489/26132897920"],[[0,"e",53],"-27259326941/13066448960"],[[4,"e",40],"660904959/52265795840"],["e16","-15"],["e18","-65/4"],["e26","-7/8"],["only123","-9577976650691753/18110098258560"]]''');price2=json.loads(r'''[["nonneg('W', (-2, 30, -1))","17028/19"],["atom29","241946139020682484815842915427490808607/566679896990193295968295931390500"],["atom256","8556121121169017292751170721213908/10157469851711011908865681789075"],["atom546","9543911228826892856381056964956331297/11628271486238766433269432512133060"],["atom621","74556336874929738093704645513924220131/32300754128441017870192868089258500"],["atom812","50481956301760801732362283199897313/20314939703422023817731363578150"],["atom868","421108456321890750672348348020415104/1066534334429656250430896587852875"],["atom881","51938124480/1059269"],["atom1001","37861358854824341975604687249469866168/11935027075760438992917176102163125"],["atom1006","38087703264351089531445139766574883/20314939703422023817731363578150"],["atom1020","2039296572410631116163099375935375968/1066534334429656250430896587852875"],["atom1039","870471360/1059269"],["atom1140","659448/4465"],["atom1141","1318896/4465"],["atom1148","130722618235711269811918854695721984/50787349258555059544328408945375"],["atom1173","38087703264351089531445139766574883/20314939703422023817731363578150"],["atom1213","1160628480/1059269"],["atom1273","578546637839866752850702801466104608/50787349258555059544328408945375"],["atom1313","6095272731510220320089520863236546944/50787349258555059544328408945375"],["atom1317","8167654469112685912422278484140508752/50787349258555059544328408945375"],["atom1334","38087703264351089531445139766574883/20314939703422023817731363578150"],["atom1391","2893450762302940377398149534662877746/50787349258555059544328408945375"],["atom1394","253593634986829524799795896063711072/50787349258555059544328408945375"],["atom1795","1222326769160557521458023450623830213/10817705392072227682941951105364875"],["atom2003","111456/4465"],["atom2034","98081280/1059269"],["atom2035","619200/893"],["atom2048","2444653538321115042916046901247660426/10817705392072227682941951105364875"],["atom2077","80296207896784908523025653641628932/50787349258555059544328408945375"],["atom2548","78542301282879269576071164690180192/50787349258555059544328408945375"],["atom2622","99822834991040752324525514131242553453/48451131192661526805289302133887750"],["atom2623","302860434655981748405708231240185856/213306866885931250086179317570575"],["atom2624","173223078716026521825977605128998144131/9690226238532305361057860426777550"],["atom2674","196949837022899246679588495830566458239/24225565596330763402644651066943875"],["atom2833","21138297509898288435851949680402096/50787349258555059544328408945375"],["atom2834","1550840562947174894408235416445276608/1066534334429656250430896587852875"],["atom3090","28844440117682114255815775595291004373/4845113119266152680528930213388775"],["atom3120","244748424365902925225688738400819457/3416117492233335057771142454325750"],["atom3481","103200/893"],["atom3658","272687689132655430333843536925041196287/290706787155969160831735812803326500"],[[1,"i",4],"5634177743734216361647794038592/534603676405842732045562199425"],[[2,"i",1],"419962767279998938847759292548293504/50787349258555059544328408945375"],["D","82/133"],["HF","459/133"],["zi('hi', (1, 37), 'C', 0, -2, 0, 2)","4778000373646429922016483391548/534603676405842732045562199425"],["zi('hi', (1, 37), 'C', 0, -1, 0, 2)","132258622307550428713969608056856/50787349258555059544328408945375"],["zi('hi', (1, 37), 'C', 0, 0, 0, 2)","1278332182695964741269547344876/10157469851711011908865681789075"],["zi('hi', (1, 37), 'C', 1, -1, -1, 2)","5882671062812221315257413820642/2673018382029213660227810997125"],["zi('hi', (1, 37), 'C', 1, -1, 0, 2)","15159585035362913209031557412823/10157469851711011908865681789075"],["zi('lo', (2, 36), 'C', 0, -2, -1, -1)","5705847280843737002515520561427132/50787349258555059544328408945375"],["zi('hi', (2, 36), 'C', 1, -2, 0, 2)","5265709234285717271403901036734027691/58141357431193832166347162560665300"],["zi('hi', (2, 36), 'C', 1, -1, 1, 1)","5523833691301212306021080298528/50787349258555059544328408945375"],["zi('hi', 'nei', (1, 37), 'C', 1, -2, 1, 0)","5653654945891812526669960702437/50787349258555059544328408945375"],["zi('hi', 'nei', (3, 53), 'C', 1, -1, -3, 1)","1155/19"],[[0,"e",0],"33269177437843102603210081011744/50787349258555059544328408945375"],[[0,"e",4],"-1506401917728825699431319387456/50787349258555059544328408945375"],[[0,"e",7],"3784974571031524330413934505107/142204577923954166724119545047050"],[[0,"e",11],"-1131771476665657242577779257881152/50787349258555059544328408945375"],[[0,"e",12],"-1770243876218721690494562101742792/50787349258555059544328408945375"],[[0,"e",13],"-5311499434021710754318219277194324/152362047775665178632985226836125"],[[0,"e",14],"67073544568264480495807071888/2673018382029213660227810997125"],[[0,"e",19],"-2933276306337553476392572882482432/253936746292775297721642044726875"],[[0,"e",22],"-1430287469708752663692031213891344/50787349258555059544328408945375"],[[0,"e",25],"-16278174351069958482990976086264/71102288961977083362059772523525"],[[0,"e",29],"402051649030003614632309572947628/1066534334429656250430896587852875"],[[0,"e",30],"-3366764589484371068012504551594176/50787349258555059544328408945375"],[[0,"e",35],"-2074511443659156745019667307147104/50787349258555059544328408945375"],[[0,"e",39],"977758768779184492130857627494144/1777557224049427084051494313088125"],[[0,"e",42],"-260176805468943875376458782167738/355511444809885416810298862617625"],[[0,"e",44],"31594151636540902731973764478464/50787349258555059544328408945375"],[[0,"e",49],"-34064771139283718973725410545963/142204577923954166724119545047050"],[[0,"e",50],"-268294178273057921983228287552/2673018382029213660227810997125"],[[0,"e",55],"-8174851088237606359543501632384/50787349258555059544328408945375"],[[0,"e",58],"7861197222329162162720518656/406298794068440476354627271563"],[[0,"e",61],"304130067538859461170250065504/50787349258555059544328408945375"],[[0,"e",63],"27268527864954281251936799088/50787349258555059544328408945375"],[[0,"e",68],"3752127724516077667987275111216/50787349258555059544328408945375"],["e16","-536/133"],["e18","-246/133"],["e26","-16/133"],["ze((3, 39), 'C', 0, -1, -1, 0)","2398726691898085581608088140100726/50787349258555059544328408945375"],["ze((0, 28), 'C', 0, -1, 1, -1)","-651091555752538317718115174976/138385147843474276687543348625"],["ze((0, 28), 'C', 0, -1, 1, -2)","-8231338718688929267377512152613822/50787349258555059544328408945375"],["ze('nei', (0, 42), 'C', 1, -2, 0, 3)","-144369119520392749013770099128806855677/581413574311938321663471625606653000"],["ze('nei', (3, 53), 'C', 1, -1, -3, 2)","-4219808421339573027837862492770389/152362047775665178632985226836125"],["ze('abs', (3, 39), 'C', 0, -2, -1)","-4888173101138036964278135165015579596/50787349258555059544328408945375"],["ze('abs', (0, 28), 'C', 0, -2, 0)","-21846291427738992877893788206301373059/24225565596330763402644651066943875"],["ze((2, 36), 'C', 0, -2, -1, -2)","2741071100580825582094863889669492/10157469851711011908865681789075"],["ze('nei', (3, 39), 'C', 0, -1, -1, -1)","10764933206743934026795949283008776/50787349258555059544328408945375"],["_o","11724/133"]]''')
explicit=json.loads(r'''{"zi('hi', (1, 37), 'C', 0, -2, 0, 2)":{"107":1,"906":-71,"1638":-12,"1642":-12,"2668":-2},"zi('hi', (1, 37), 'C', 0, -1, 0, 2)":{"150":1,"970":-71,"1740":-12,"1748":-12,"2756":-2},"zi('hi', (1, 37), 'C', 0, 0, 0, 2)":{"57":1,"846":-71,"2563":-24,"2766":-2},"zi('hi', (1, 37), 'C', 1, -1, -1, 2)":{"589":1,"1913":-72,"2953":-24,"3771":-1},"zi('hi', (1, 37), 'C', 1, -1, 0, 2)":{"612":1,"1985":-72,"2766":-12,"3044":-12,"4047":-1},"zi('lo', (2, 36), 'C', 0, -2, -1, -1)":{"292":-23,"1351":71,"2300":12,"2308":12,"3283":2},"zi('hi', (2, 36), 'C', 1, -2, 0, 2)":{"654":2,"2095":-72,"2835":-12,"3166":-12,"3711":-1},"zi('hi', (2, 36), 'C', 1, -1, 1, 1)":{"587":6,"1905":-72,"2943":-12,"2951":-12,"3660":-1},"zi('hi', 'nei', (1, 37), 'C', 1, -2, 1, 0)":{"482":9,"2935":-12,"3763":-1},"zi('hi', 'nei', (3, 53), 'C', 1, -1, -3, 1)":{"682":7,"3277":-12,"3875":-1},"ze((3, 39), 'C', 0, -1, -1, 0)":{"382":-60,"1347":71,"2375":24,"3496":2},"ze((0, 28), 'C', 0, -1, 1, -1)":{"420":-13,"974":71,"1644":12,"1740":12,"2668":2},"ze((0, 28), 'C', 0, -1, 1, -2)":{"912":71,"1583":12,"1634":12,"2622":2},"ze('nei', (0, 42), 'C', 1, -2, 0, 3)":{"2585":12,"3658":1},"ze('nei', (3, 53), 'C', 1, -1, -3, 2)":{"3879":1},"ze('abs', (3, 39), 'C', 0, -2, -1)":{"361":1},"ze('abs', (0, 28), 'C', 0, -2, 0)":{"27":1},"ze((2, 36), 'C', 0, -2, -1, -2)":{"1317":71,"2248":12},"ze('nei', (3, 39), 'C', 0, -1, -1, -1)":{"382":-3,"2426":12,"3500":2}}''');regen=geometry(rd);assert len(explicit)==19 and all(regen.get(k)==row for k,row in explicit.items())
def priced(pr):
 terms=[];ns=[0,0,0]
 for k,x in pr:
  q=F(x)
  if isinstance(k,str) and k.startswith(('zi','ze')):
   assert k in explicit;v=lin([(j,ie['atom'+i])for i,j in explicit[k].items()]);eq=k.startswith('ze')
  elif isinstance(k,list):v=read(k);eq=k[1]=='e'
  elif k=='_o':v=one;eq=False;ns[2]+=1
  elif k in physical:v=physical[k];eq=k in ('e16','e18','e26','only123')
  else:v=read(k);eq=False
  assert eq or q>0;ns[int(eq)]+=1;terms.append((q,v))
 return lin(terms),ns
r,n=priced(price1);assert lin([(1,r),(F(179359,2)-462,one),(2,vec(nt['C339']))])==G('337')
assert vec(nt['C339'])==lin([(1,vec(nt['C339']))]) and F(179359,2)+2>89680
print('PASS 45-row conditional price C339=231 from shell integrality',n)
r,n=priced(price2);assert r==lin([(1,G('222')),(1,G('014')),(1,G('335'))]);assert dict((k,w)for k,w in price2 if isinstance(k,str))['_o']=='11724/133';assert F(11724,133)>0
print('PASS literal/native 19 station inequalities/equalities regenerated; 90-row witness for H+F+S >= 11724/133 > 0',n)

```

Independent cloud replay from the three hash-pinned archives reconstructed [319,109,96,66,66] native profiles, all 19 geometry rows, both exact 138-coordinate decompositions and the positive 11724/133 contradiction; exit zero.
