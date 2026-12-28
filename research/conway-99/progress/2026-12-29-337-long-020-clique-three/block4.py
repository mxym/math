from itertools import combinations,combinations_with_replacement
from collections import Counter
from functools import lru_cache
def table(a):
 T=Counter(); details={}
 e_eff=(40-a)//2
 for cols in combinations_with_replacement(range(16),6):
    e=sum(x.bit_count() for x in cols)
    if not e_eff<=e<=14:continue
    if any((x&y).bit_count()>2 for x,y in combinations(cols,2)):continue
    for uv in (0,1):
      nn=e-e_eff-uv
      if nn not in(0,1):continue
      if nn>0:neg_edges=list(combinations(range(6),2))
      else:neg_edges=[None]
      for nnedge in neg_edges:
        if nnedge and (cols[nnedge[0]]&cols[nnedge[1]]).bit_count()>1:continue
        G=[0]*11
        def add(i,j):G[i]|=1<<j;G[j]|=1<<i
        add(0,1);add(0,2)
        if uv:add(3,4)
        if nnedge:add(5+nnedge[0],5+nnedge[1])
        for j,col in enumerate(cols,5):
          for i in range(4):
            if col>>i&1:add(i+1,j)
        if any((G[i]&G[j]).bit_count()>2-(G[i]>>j&1)for i,j in combinations(range(11),2)):continue
        val=[0,1,1,1,1,-1,-1,-1,-1,-1,-1]
        H=[4*val[i]+sum(y for j,y in enumerate(val)if G[i]>>j&1)for i in range(11)]
        assert H[0]==2 and sum(x*y for x,y in zip(val,H))==a
        key=(H[1]+H[2],H[3],H[4],sum(H[1:]),sum(x*x for x in H[1:]))
        T[key]+=1;details.setdefault(key,(cols,uv,nnedge,H))
 return T,details
def E(s,n):
 q,r=divmod(s,n);return (n-r)*q*q+r*(q+1)**2
def check(R,a):
 # six exterior classes: A+ near/−near/B near and A+ far/A−far/zeros
 ns,hu,hv,tot,ene=R
 rem=7*a+8-4-ene
 if rem<0:return False
 budget=range(-8,9) # near each 2 vertices and outside remainder <=20
 for bp in budget:
  for am in budget:
   ap=2-ns-bp-am
   apf=a-10-ns-hu-bp-ap
   amf=a-10-ns-hv-bp-am
   z=-36-2-tot-(ap+am+bp+apf+amf)
   if sum(E(s,n)for s,n in zip((ap,am,bp,apf,amf,z),(2,2,2,16,16,20)))<=rem:return True
 return False
def stage(a):
 tab,info=table(a)
 print('oneblock',a,sum(tab.values()),len(tab),'min energy',min(k[-1]for k in tab),flush=True)
 allowed=sorted(k for k in tab if k[-1]+3*min(x[-1]for x in tab)+4<=7*a+8)
 print('oneblockcut',a,len(allowed),allowed,flush=True)
 cells={(0,0,0,0,0):1}
 for i in range(4):
   new=Counter()
   for x,n in cells.items():
    for y in allowed:
      if x[-1]+y[-1]+(3-i)*min(q[-1]for q in allowed)+4>7*a+8:continue
      z=tuple(t+v for t,v in zip(x,y))
      new[z]+=n
   cells=new
 surviving={k:z for k,z in cells.items() if check(k,a)}
 print('fourblock',a,len(cells),len(surviving),sum(surviving.values()),flush=True)
 print('survivors example',list(surviving)[:20],flush=True)
 return tab,allowed,surviving
