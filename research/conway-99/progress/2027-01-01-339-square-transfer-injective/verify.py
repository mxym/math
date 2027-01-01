"""Physical square-transfer inverse. Standard library; no search budget and no external input."""
from collections import Counter
from itertools import combinations,permutations,product
R=tuple(range(7))
pairs=list(map(frozenset,combinations(R,2)))
def bit(i,j):return 1<<pairs.index(frozenset((i,j)))
def tri(*Q):return sum(bit(*e)for e in combinations(Q,2))
def desc(q):
 a,b,c,d,e,f,g=q
 key=(tri(a,g)|tri(b,e)|tri(c,e,f)|tri(d,f,g),bit(a,c)|bit(b,d),bit(c,d))
 h=frozenset((frozenset((a,c)),frozenset((b,d))))
 return key,(h,frozenset((c,d)),frozenset((e,g)))
def candidate_pairs():
 rows={};data={}
 for q in permutations(R):
  k,v=desc(q)
  assert data.setdefault(k,v)==v
  rep=rows.setdefault(k,q)
  assert q==rep or q==tuple(rep[i]for i in (1,0,3,2,6,5,4))
 assert len(rows)==2520
 q=R;k,t=desc(q);out=[];cnt=[0]*5
 for k2,p in sorted(rows.items()):
  n,h,s=k2;u,v,w=k
  if n&v or h&u or n&u&(s|w):continue
  cnt[0]+=1
  es=[t[0],data[k2][0]];U=es[0]|es[1];ss=[t[1],data[k2][1]]
  if 2*len(U)+len(set(ss)-U)>11:continue
  cnt[1]+=1
  if es[0]==es[1]:continue
  cnt[2]+=1;rz={};ok=True
  for edge,z in zip(es,ss):
   Y=frozenset.union(*edge)
   for pr in map(frozenset,combinations(Y,2)):
    r=2 if pr in edge else int(pr==z)
    if rz.setdefault(pr,r)!=r:ok=False
  if not ok:continue
  cnt[3]+=1
  if any(len(A&frozenset.union(*edge))+sum(frozenset((A,B))in es for B in edge)>1 for edge in es for A in U-edge):continue
  cnt[4]+=1;out.append((q,p))
 assert cnt==[412,412,388,86,50]
 return out
class Clash(Exception):pass
def analyze(rows,edge):
 m=len(rows);ff=7+4*m
 corners=[tuple(range(7+4*j,11+4*j))for j in range(m)]
 hard=[(frozenset((q[0],q[2])),frozenset((q[1],q[3])))for q in rows]
 soft=[frozenset(q[2:4])for q in rows]
 # Two witness slots per unordered positive pair. For a hard pair both are mandatory.
 allk=sorted(set(soft)|{k for h in hard for k in h},key=lambda k:tuple(sorted(k)))
 ptr={k:(ff+2*i,ff+2*i+1)for i,k in enumerate(allk)};n=ff+2*len(allk)
 P=set(R);N=set(range(7,ff));hist=Counter()
 for rr in product(*(ptr[k]for k in soft)):
  for ee in product((0,1),repeat=m):
   used=sorted(P|N|set(rr)|{v for h in hard for k in h for v in ptr[k]});zeros=set(used)-P-N
   a=[[0]*n for _ in range(n)];ed=lambda u,v:a[u][v]
   for u in used:a[u][u]=-1
   def fix(u,v,t):
    if ed(u,v)==-t:raise Clash('conflict')
    if ed(u,v)==t:return 0
    a[u][v]=a[v][u]=t;return 1
   def induce(vs,links):
    assert len(set(vs))==len(vs)
    es={frozenset(k)for k in links}
    for i,j in combinations(vs,2):fix(i,j,1 if frozenset((i,j))in es else -1)
   try:
    induce(R,[(rows[0][4],rows[0][6])]if edge else [])
    for k in allk:
     for u in ptr[k]:
      if u in zeros:
       for v in P:fix(u,v,1 if v in k else -1)
    Hs=[]
    for j,(q,W,(b1,b2))in enumerate(zip(rows,corners,hard)):
     a0,b,c,d,e,f,g=q;Y=q[:4];h1=ptr[b1];h2=ptr[b2][::1 if not ee[j]else -1];H=h1+h2;Hs.append(H)
     for w,near in zip(W,((a0,g),(b,e),(c,e,f),(d,f,g))):
      for p in P:fix(w,p,1 if p in near else -1)
     links=list(zip(W,W[1:]+W[:1]))+list(zip(W,Y))+list(zip(h1,h2))
     links += [(v,p)for v in h1 for p in b1]+[(v,p)for v in h2 for p in b2]
     induce(W+Y+H,links)
     for w,k in zip(W,(1,1,-1,-1)):fix(rr[j],w,k)
     for v in H:fix(rr[j],v,-1)
    # Monotone propagation. No iteration cap: every change fixes an unknown unordered edge.
    while True:
     change=0
     for j,(q,W,H) in enumerate(zip(rows,corners,Hs)):
      y=set(q[:4])
      for u in used:
       assert all(ed(u,p)!=0 for p in P)
       z=1 if u in P else (-1 if u in N else 0)
       rhs=2*z-3*(int(u in y or u in H)-int(u in W))+sum(ed(u,p)==1 for p in y)
       c=sum(ed(u,v)==1 for v in W)-sum(ed(u,v)==1 for v in H)
       add=[v for v in W if ed(u,v)==0];sub=[v for v in H if ed(u,v)==0]
       lo,hi=c-len(sub),c+len(add)
       if not lo<=rhs<=hi:raise Clash('station equation')
       if rhs==hi or rhs==lo:
        sign=1 if rhs==hi else -1
        for v in add:change+=fix(u,v,sign)
        for v in sub:change+=fix(u,v,-sign)
       if u not in W and u not in q[4:]and u!=rr[j]:
        seen=sum(ed(u,w)==1 for w in W)
        if seen>1:raise Clash('square cap')
        if seen==1:
         for w in W:
          if ed(u,w)==0:change+=fix(u,w,-1)
     for u,v in combinations(used,2):
      common=sum(ed(u,w)==ed(v,w)==1 for w in used)
      if common>2-(ed(u,v)==1):raise Clash('codegree')
      if common==2:change+=fix(u,v,-1)
      if common==2-(ed(u,v)==1):
       for w in used:
        if ed(u,w)==1 and ed(v,w)==0:change+=fix(v,w,-1)
        if ed(v,w)==1 and ed(u,w)==0:change+=fix(u,w,-1)
     for u in used:
      known=sum(ed(u,v)==1 for v in used)
      assert all(ed(u,p)!=0 for p in P)
      pos=sum(ed(u,p)==1 for p in P);neg=sum(ed(u,v)==1 for v in N)
      cap=pos+(8 if u in P else 4 if u in zeros else 0)
      if neg>cap or known>14:raise Clash('degree')
      if neg==cap:
       for v in N:
        if ed(u,v)==0:change+=fix(u,v,-1)
     if not change:break
    hist['passes']+=1
   except Clash as x:hist[x.args[0]]+=1
 assert sum(hist.values())==4**m
 return hist
def main():
 for e in (0,1):
  h=analyze((R,),e);assert h['passes']==4;print('single mark control',e,dict(h))
 pp=candidate_pairs();t=Counter()
 for i,v in enumerate(pp):
  h=analyze(v,0);assert not h['passes'],(i,v,h)
  t+=h
 assert len(pp)==50 and sum(t.values())==800
 assert dict(t)=={'station equation':456,'codegree':344}
 print('double marks, physical boards, live',len(pp),sum(t.values()),t['passes']);print(dict(sorted(t.items())))
if __name__=='__main__':main()
