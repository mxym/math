from itertools import combinations
from collections import Counter
from math import prod,factorial

def matchrows(x,ids):
 cols=tuple(j for j,m in enumerate(x)if m); tri={c:k for k,c in enumerate(ids)if len(c)==3}
 def pairs(i,A,B):
  out=Counter()
  for j in A:
   for k in B:
    t=tuple(sorted((i,j,k)))
    if t in tri:out[tri[t]]+=prod(factorial(v)for v in Counter(t).values())
  return out
 seen=set();ans=[]
 def add(d):
  key=tuple(sorted((j,c)for j,c in d.items()if c))
  if key and key not in seen:seen.add(key);ans.append((dict(key),0))
 for i in cols:
  sig=[(k,u)for k,z in enumerate(ids)if len(z)==2 for j,u in (z,)if j==i]
  for sz in range(1,len(cols)):
   for a in combinations(cols,sz):
    b=tuple(j for j in cols if j not in a)
    if cols[0]not in a:continue
    di=pairs(i,a,b);row={h:-v for h,v in di.items()};up=dict(di)
    for h,u in sig:
     m=sum(u[j]for j in a)
     if m%2:row[h]=1
     if min(m,14-m):up[h]=-min(m,14-m)
    add(row);add(up)
  # Count matching edges between subsets not covering all neighbor colors.
  for sz in range(2,len(cols)):
   for union in combinations(cols,sz):
    for s in range(1,sz):
     for a in combinations(union,s):
      if union[0]not in a:continue
      b=tuple(j for j in union if j not in a);up=dict(pairs(i,a,b))
      for h,u in sig:
       m=min(sum(u[j]for j in a),sum(u[j]for j in b))
       if m:up[h]=-m
      add(up)
 return ans

from collections import Counter
from itertools import combinations_with_replacement

def sphere(x,gg,i,u):
 cols=tuple(j for j,n in enumerate(x)if n)
 near=tuple(j for j,n in enumerate(u)if n)
 far=tuple(j for j in cols if x[j]-u[j]-(i==j)>0)
 # A directed near point, its mate's color b, and a possible local signature w.
 # y is an ordered color incidence only; the mates themselves do not become labels.
 y=[(a,b,w) for a in near for b in near if u[b]>(a==b)
    for w in sorted(gg[a]) if all(w[c]>=(c==i)+(c==b) for c in cols)]
 # z=one far point, disjoint-neighbor pair colors a,b, far color c.
 z=[(a,b,c) for a,b in combinations_with_replacement(near,2)if u[a]>(a==b)
    for c in far if any(x[i]-w[i]-(c==i)>=1 and all(w[k]>=(k==a)+(k==b)for k in {a,b})for w in gg[c])]
 # Purely nonnegative vector of these counts. Row scaling avoids half coefficients.
 k=len(y);n=k+len(z);rows=[]
 def add(eq,rhs=0):
  d={h:v for h,v in eq.items()if v}
  if d or rhs:rows.append((d,rhs))
 for a in near:add({h:1 for h,(aa,b,w)in enumerate(y)if aa==a},u[a])
 for a,b in combinations_with_replacement(near,2):
  if a!=b:add({h:((aa,bb)==(a,b))-((aa,bb)==(b,a))for h,(aa,bb,w)in enumerate(y)})
  # y_ab counts M_ab for a!=b and 2M_aa for a=b.
  d={h:1 for h,(aa,bb,w)in enumerate(y)if (aa,bb)==(a,b)}
  d.update({k+h:1+(a==b)for h,(aa,bb,c)in enumerate(z)if (aa,bb)==(a,b)})
  add(d,u[a]*(u[b]-(a==b)))
 for c in far:add({k+h:1 for h,(a,b,cc)in enumerate(z)if cc==c},x[c]-u[c]-(c==i))
 for a in near:
  for c in cols:
   d={h:w[c]-(i==c)-(b==c)for h,(aa,b,w)in enumerate(y)if aa==a}
   d.update({k+h:-int(aa==a)-int(bb==a)for h,(aa,bb,cc)in enumerate(z)if cc==c})
   add(d)
 cap=[u[a]for a,b,w in y]+[min(x[c]-u[c]-(c==i),u[a]*(u[b]-(a==b))//(1+(a==b)))for a,b,c in z]
 return rows,cap

from itertools import combinations,combinations_with_replacement
from collections import Counter,defaultdict


def deep(x,gg,i,u,mother):
 ids0,elm,ile=mother;cols=tuple(j for j,n in enumerate(x)if n)
 near=tuple(j for j,n in enumerate(u)if n);far=tuple(j for j in cols if x[j]-u[j]-(i==j)>0);fc=tuple(x[c]-u[c]-(i==c)for c in range(len(x)))
 n0=len(ids0);sig=dict((v,k)for k,v in enumerate(ids0)if len(v)==2);jroot=sig[i,u]
 y=[(a,b,w)for a in near for b in near if u[b]>(a==b)for w in sorted(gg[a])
     if all(0<=w[c]-(c==i)-(c==b)<=fc[c]for c in cols)]
 z=[(a,b,c,w)for a,b in combinations_with_replacement(near,2)if u[a]>(a==b)
    for c in far for w in sorted(gg[c]) if all(0<=w[k]-(k==a)-(k==b)<=fc[k]-(k==c)for k in cols)]
 eq=list(elm);iq=list(ile)+matchrows(x,ids0);qy=n0;qz=qy+len(y)
 def add(eqset,row,rhs):
  d={k:v for k,v in row.items()if v}
  if d or rhs:eqset.append((d,rhs))
 by=defaultdict(Counter);dy=defaultdict(Counter);yz=defaultdict(Counter);fw=defaultdict(Counter);zb=defaultdict(Counter);zz=defaultdict(Counter)
 for h,(a,b,w)in enumerate(y,qy):
  by[a,w][h]=-1;dy[a][h]=1;yz[a,b][h]=1
  for c in cols:
   e=w[c]-(i==c)-(b==c)
   if e:fw[a,c][h]=e
 for h,(a,b,c,w)in enumerate(z,qz):
  by[c,w][h]=-1;zz[c][h]=1;zb[a,b][h]=1+(a==b)
  fw[a,c][h]-=1;fw[b,c][h]-=1
 for g,ix in sig.items():
  d=by[g].copy();d[ix]=1;add(eq,d,int(ix==jroot))
 for a in near:add(eq,dy[a],u[a])
 for a,b in combinations_with_replacement(near,2):
  if a!=b:
   d=yz[a,b].copy();d.subtract(yz[b,a]);add(eq,d,0)
  d=yz[a,b].copy();d.update(zb[a,b]);add(eq,d,u[a]*(u[b]-(a==b)))
 for c in far:add(eq,zz[c],fc[c])
 for a in near:
  for c in cols:add(eq,fw[a,c],0)
 # Per-root matching parity. y counts endpoints in the chosen side only.
 for sz in range(1,len(near)):
  for A in combinations(near,sz):
   if near[0] not in A or sum(u[a]for a in A)%2==0:continue
   row=Counter()
   for a in A:
    for b in near:
     if b not in A:row.subtract(yz[a,b])
   add(iq,row,-1)
 caps=[x[w[0]]if len(w)==2 else 231 for w in ids0]+[u[a]for a,b,w in y]+[min(fc[c],u[a]*(u[b]-(b==a))//(1+(a==b)))for a,b,c,w in z]
 return eq,iq,caps

import ast

def restrict(cells,V,pre,proof):
    match,plain,full=proof
    def stats(g):return len(g),sum(len(s) for gg in g.values()for s in gg.values())
    tg=cells.genprops(pre)
    def prune(g):return cells.stabilize({a:d for a,d in g.items()if all(d[j]for j,x in enumerate(a[1])if x)},tg)
    g=prune({a:{j:set(s)for j,s in gg.items()}for a,gg in pre.items()})
    assert stats(g)==(371,13799)
    assert len(match)==1
    for stage in match:
      for nm,items in stage.items():
        a,x=ast.literal_eval(nm);ids,eq,iq=cells.matrix(a,x,g[a,x]);iq=iq+matchrows(x,ids)
        rows=[*eq,*[({h:-v for h,v in row.items()},-b)for row,b in eq],*iq]
        caps=[x[z[0]]if len(z)==2 else 231 for z in ids];seen=set()
        for j,S,pr in items:
          assert 0<=j<len(ids) and len(ids[j])==2 and j not in seen and S>0;seen.add(j)
          co=Counter();con=0;si=set()
          for k,m in pr:
            assert type(k)is int and 0<=k<len(rows)and k not in si and type(m)is int and m>0;si.add(k)
            row,b=rows[k];con+=m*b
            for h,c in row.items():co[h]+=m*c
          co[j]-=S;assert con+sum(max(0,-co[h])*u for h,u in enumerate(caps))<S
        for j in seen:
          v,u=ids[j];g[a,x][v].remove(u)
    g=prune(g);assert stats(g)==(371,13473)
    def impossible(eq,iq,caps,pr):
      row=[*eq,*iq];co=Counter();rhs=0;seen=set()
      for k,m in pr:
        assert type(k)is int and 0<=k<len(row)and k not in seen and type(m)is int and m and (k<len(eq)or m<0);seen.add(k)
        rr,b=row[k];rhs+=m*b
        for h,c in rr.items():co[h]+=m*c
      assert rhs>sum(max(0,c)*caps[h]for h,c in co.items())
    ss=[]
    for depth,stages,wants in [(0,plain,[(371,11182),(371,11167)]),(1,full,[(370,10882),(369,10839)])]:
      assert len(stages)==len(wants)
      for stage,want in zip(stages,wants):
        mother={};rem=[]
        for n,pr in stage.items():
          at,x,i,u=ast.literal_eval(n);root=(at,x);gg=g[root];assert u in gg[i];rem.append((root,i,u))
          if depth:
            if root not in mother:mother[root]=cells.matrix(at,x,gg)
            eq,iq,cap=deep(x,gg,i,u,mother[root])
          else:eq,cap=sphere(x,gg,i,u);iq=[]
          impossible(eq,iq,cap,pr)
        for root,i,u in rem:g[root][i].remove(u)
        g=prune(g);assert stats(g)==want
        print('PASS successive root-sphere stage',depth,len(rem),'certificates, remaining',want)
      ss.append({a:{j:set(t)for j,t in gg.items()}for a,gg in g.items()})
    return ss
