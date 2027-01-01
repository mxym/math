from itertools import permutations,combinations
def records():
 ds=[tuple((c+s*i)%6 for i in range(6))for c in range(6)for s in(1,-1)]
 F=set()
 for p in permutations(range(6)):
    N=[1<<((i-1)%6)|1<<((i+1)%6)|1<<(6+p[i])for i in range(6)]+[1<<(6+(i-1)%6)|1<<(6+(i+1)%6)|1<<p.index(i)for i in range(6)]
    colors=[]
    for z in combinations(range(6),2):
     for w in combinations(range(6,12),2):
       t=sum(1<<i for i in z+w)
       if any((t&m).bit_count()!=1 for m in N):continue
       if any((N[i]&N[j]).bit_count()+(N[i]>>j&1)>1 for i,j in combinations(z+w,2)):continue
       colors.append(t)
    co=set(colors)
    for a,b in combinations(sorted(co),2):
       c=4095^a^b
       if a&b or c<=b or c not in co:continue
       F.add(p+(a,b,c))
 def transf(rec,f,sw):
    pp,cs=rec[:6],rec[6:];p=[None]*6
    for i,j in enumerate(pp):
       x,y=(f[6+j],f[i])if sw else (f[i],f[6+j]);p[x]=y-6
    return tuple(p)+tuple(sorted(sum(1<<f[i]for i in range(12)if c>>i&1)for c in cs))
 def reduce(gens):
    T=set(F);out=[]
    while T:
       r=min(T);out.append(r)
       orbit={transf(r,f,sw)for f,sw in gens}
       assert orbit<=T
       T-=orbit
    return out
 full=[((tuple(6+i for i in p)+q)if sw else (p+tuple(6+i for i in q)),sw)for sw in(0,1)for p in ds for q in ds]
 last=[(tuple(range(6))+tuple(6+i for i in q),False)for q in ds]
 return reduce(full),reduce(last),sorted(F)

def form(a,b,c):
 N=[0]*27
 def ed(x,y): N[x]|=1<<y;N[y]|=1<<x
 for j in range(3):
    for i in range(6): ed(6*j+i,6*j+(i+1)%6)
 for t,((g,h),r) in enumerate(zip(combinations(range(3),2),(a,b,c))):
    for j in range(3):ed(18+3*t+j,18+3*t+(j+1)%3)
    for i in range(6):ed(6*g+i,6*h+r[i])
    for v,T in enumerate(r[6:]):
       for j in range(12):
          if T>>j&1:ed(6*(g if j<6 else h)+j%6,18+3*t+v)
 return N
"""Exact binary triple cover. All use (99,14,1,2) common neighbor budgets, no floating point."""
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
def doms():
 ks=[list(range(6*k,6*k+6))for k in range(3)];pp=[list(range(18+3*j,21+3*j))for j in range(3)]
 return [list(product(*pp))]+[[p+(s,)for p in combinations(ks[i],2)for s in pp[j]]for i,j in enumerate([2,1,0])]+[list(product(*ks))]
ds=doms();P=[sorted({a for t in d for a in combinations(sorted(t),2)})for d in ds]
def solve(d,p,cap,msk):
 usable=[t for t in d if t in msk and all(cap[a]for a in combinations(sorted(t),2))]
 slots={a:[]for a in p};tabs={}
 for k,t in enumerate(usable):
    a=tuple(combinations(sorted(t),2));tabs[k]=a
    for u in a:slots[u].append(k)
 M={u:sum(1<<i for i in slots[u])for u in p}
 rs=dict(cap);nodes=0
 def g(bits):
    nonlocal nodes;nodes+=1
    for k,m in rs.items():
       if not m:bits&=~M[k]
    target=None;opts=0;cmin=99999
    for k,m in rs.items():
       if m:
          a=bits&M[k];n=a.bit_count()
          if n<m:return False
          score=n if m==1 else n*(n-1)//2
          if score<cmin:cmin=score;target=k;opts=a
    if target is None:return True
    options=[]
    while opts:q=opts&-opts;opts-=q;options.append(q.bit_length()-1)
    new=bits&~M[target]
    for ts in combinations(options,rs[target]):
       keys=[k for t in ts for k in tabs[t]]
       for k in keys:rs[k]-=1
       ok=min(rs[k]for k in keys)>=0 and g(new)
       for k in keys:rs[k]+=1
       if ok:return True
    return False
 return g((1<<len(usable))-1),nodes
def run(N,lim=4):
 stat=[];p=N
 for d,ps in zip(ds[:lim],P):
    cap={a:2-(N[i]>>j&1)-(N[i]&N[j]).bit_count()for a in ps for i,j in [a]}
    avail={t for t in d if all(((sum(1<<v for v in t)&N[i]).bit_count()+(i in t)<=2)for i in range(27))}
    good,n=solve(d,ps,cap,avail);stat.append(n)
    if not good:return False,stat
 return True,stat

def joint(ms,cap,N,x):
 ds0=[(t,s)for t,sg in ms.items()for s in sg];c0=dict(cap)
 for i in range(18):
    x0=x[i]//9;p=4-2*x0-sum(x[j]//9 for j in range(18)if i//6!=j//6 and N[i]>>j&1)
    assert p%2==0
    if p<0 or p>8:return False
    c0[-1,i]=p//2
 slots={k:0 for k in c0};sig=[];mm={}
 for n,(t,s)in enumerate(ds0):
    k=list(combinations(sorted(t),2))+([(-1,i)for i in t]if s==1 else [])
    sig.append(k);mm[t]=mm.get(t,0)|1<<n
    for ps in k:slots[ps]|=1<<n
 def g(bits):
    cand=[]
    for k,v in c0.items():
       if not v:bits&=~slots[k]
    for k,v in c0.items():
       if v:
          b=bits&slots[k];idx=[j for j in range(len(ds0))if b>>j&1]
          if len(idx)<v:return False
          import math
          cand.append((math.comb(len(idx),v),k,idx))
    if not cand:return True
    _,k,idx=min(cand);v=c0[k];new=bits&~slots[k]
    for ids in combinations(idx,v):
       ts={ds0[i][0]for i in ids}
       if len(ts)!=len(ids):continue
       nb=new
       for t in ts:nb&=~mm[t]
       ks=[u for i in ids for u in sig[i]]
       for u in ks:c0[u]-=1
       ok=all(c0[u]>=0 for u in ks)and g(nb)
       for u in ks:c0[u]+=1
       if ok:return True
    return False
 return g((1<<len(ds0))-1)

def passes(N,allp=False):
 ps=P[4];cap={a:2-(N[i]>>j&1)-(N[i]&N[j]).bit_count()for a in ps for i,j in [a]}
 ms={t:(1,-1)for t in ds[4] if all((N[i]&sum(1<<v for v in t)).bit_count()+(i in t)<=2 for i in range(27))and all(cap[k]for k in combinations(t,2))}
 h=0
 for ph in product((1,-1),repeat=2):
    sg=(1,)+ph;x=[9*sg[i//6]*(-1)**i if i<18 else 0 for i in range(27)]
    if joint(ms,cap,N,x):h+=1
 return h

def main():
 rec=records();assert tuple(map(len,rec))==(6,18,216)
 counts=Counter();tot=0;scores=[]
 for a,b,c in product(*rec):
    N=form(a,b,c);tot+=1
    assert len(N)==27 and all(n.bit_count()==6 for n in N)
    if any((N[i]&N[j]).bit_count()+(N[i]>>j&1)>2 for i,j in combinations(range(27),2)):continue
    ok,ts=run(N,5);counts[len(ts),ok]+=1
    if ok:scores.append(passes(N))
 print('DOMAIN',tot,counts,flush=True)
 print('PHYSICAL SIGNED',scores,flush=True)
 assert tot==23328 and sum(counts.values())==879
 assert counts=={(1,False):632,(2,False):52,(3,False):4,(4,False):6,(5,False):175,(5,True):10}
 assert scores==[0]*10
if __name__=='__main__':main()
