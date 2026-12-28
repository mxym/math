from pathlib import Path
from itertools import combinations,product
import runpy,json
from collections import Counter
P=Path(__file__).resolve().parent;s=runpy.run_path(str(P/'survey.py'));g=s['g'];F=s['full']
def ip(a,b):return (0,1,2,-4,4,-2,-1)[(g['dot'](a[5],b[6])+a[8]*a[7]*b[7])%7]
def one(x,a,b):return x*a*b<0 and sorted([abs(x),abs(a),abs(b)])==[2,2,4]
def tau(n,k):
 if not k:return 10**7 if n else 0
 q,x=divmod(n,k);return k*q*(q-1)//2+x*q
tiers={(r['n'],r['seed']):r for r in json.loads((P/'tiers.json').read_text())}
tables=[]
for n in (7,6):
 for seed,rank in g['anchors'](n):
  gr,*_=g['root'](seed,n);c=tiers[n,seed]
  xs=F(seed,n);zs=[u for u in xs if u[0]==0];pos=[u for u in xs if u[0]>0];L=len(zs)
  zz=[[ip(a,b)for b in zs]for a in zs]
  # each positive candidate's increments for single zero and for pairs of zeros
  vc=[]
  for h in pos:
   t=[ip(z,h)for z in zs];cross=[int(abs(b)==1)+sum(one(b,x,y)for x,y in zip(z[4],h[4]))for b,z in zip(t,zs)]
   pair={(i,j):one(zz[i][j],t[i],t[j])for i,j in combinations(range(L),2)}
   vc.append((h[0],t,cross,pair,h[9]))
  info=[]
  for mask in range(1<<L):
   Z=[j for j in range(L)if mask>>j&1];pairs=list(combinations(Z,2));D=list(combinations(Z,3));z=len(Z)
   if any(not zz[i][j]for i,j in pairs):continue
   ex=sum(abs(zz[i][j])==1 for i,j in pairs);hc=sum(zs[i][2]for i in Z)+sum(abs(zz[i][j])==4 for i,j in pairs)
   cen=sum(sum(one(zz[i][j],x,y)for x,y in zip(zs[i][4],zs[j][4]))for i,j in pairs)
   tri=sum(one(zz[i][j],zz[i][k],zz[j][k])for i,j,k in D)
   d0=max(0,(18*hc-9*ex-(n+z)*(36-n-z)+35)//36)
   stocks={};st1={};st2={}
   for p,t,extra,qq,key in vc:
    if all(t[i]for i in Z):
     cost=p+sum(extra[i]for i in Z)+sum(qq[i,j]for i,j in pairs)
     for st in (stocks,st1 if p==1 else st2):st[key]=min(cost,st.get(key,cost))
   from itertools import accumulate
   cs=[list(accumulate(sorted(st.values())[:55],initial=0))for st in (stocks,st1,st2)]
   info.append([z,d0,ex,cen,tri,cs,mask])
  vals={}
  for f in range(n,56):
   best=10**5; witness=None
   for z,d0,ex,cen,tri,(cost,pt,ht),mask in info:
    m=f-n-z
    if m<0 or len(cost)<=m:continue
    N=f-n
    for y in range(max(0,m-(len(ht)-1)),min(m,len(pt)-1,c['u1t0'],c['u2t0']-z)+1):
     w=m-y;h=z+y
     if z>c['u0t0']:continue
     q=max(tau(h,c['u2t1']),max(tau(z,c['u0t1']),cen)+tau(y,c['u1t1']))
     j=max(tau(h,c['u2t2']),max(tau(z,c['u0t2']),cen+ex)+tau(y,c['u1t2']))
     ea=max(tau(N,10),ex+tri+tau(m,10))
     val=d0+max(ex+cen+tri+max(cost[m],pt[y]+ht[w])+tau(m,10),
                y+2*w+max(q+ea,j+tri+tau(w,10)))
     if val<best:best=val;witness=(mask,z,y)
   vals[f]=(best,witness)
  tables.append((n,seed,vals));print(n,seed,[(f,vals[f])for f in (27,28,29,35,45,54)],flush=True)
(P/'reanchor.json').write_text(json.dumps(tables))
