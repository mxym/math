from deck import *
from itertools import product
# Explicitly sign-preserving relabel b and the two other decks independently.
def autom():
 out=[]
 cy=[0]
 while len(cy)<8:cy.append(min(i for i in range(8)if i not in cy and cnt(nb[i]&nb[cy[-1]])==1))
 for k in range(8):
  for s in [-1,1]:
   a={i:cy[(k+s*t)%8] for t,i in enumerate(cy)}
   for j in range(8,16):a[j]=next((w for w in range(8,16)if nb[w]==mask(a[i]for i in xs(nb[j]))),-1)
   if min(a.values())>=0:out.append(tuple(a[i]for i in range(16)))
 return out
aut=autom()
for p in aut:
 assert sorted(p)==list(range(16)) and all((x<8)==(p[x]<8) for x in range(16))
 assert all(mask(p[j] for j in xs(nb[i]))==nb[p[i]]for i in range(16))
 assert all(mask(p[j]for j in xs(v)) in gr for v in gr)
 assert all(mask(p[j]for j in xs(v)) in sel for v in sel)
def tags(G):
 data=gr.keys() if G else sel
 return sorted(set(min((mask(a[i] for i in xs(r)),a[p],a[n]) for a in aut) for r in data for p in xs(r&L) for n in xs(r&H) if not(nb[p]>>n&1)))
BT,FT=tags(True),tags(False)
def construct(tags):
 maps=[];vv=2;groups=[];n=44;D=[0]*n;F=[[0]*n for i in range(3)];selg=[[0]*n for _ in range(3)];sc=[];V=[0]*n
 for k,(r,p,m) in enumerate(tags):
  mm=[-1]*16;mm[p]=0;mm[m]=1
  for i in range(16):
   if mm[i]==-1:mm[i]=vv;vv+=1
  maps.append(mm);F[k][0]=1;F[k][1]=-1
  for i,q in enumerate(mm):
   D[q]|=mask(mm[j]for j in xs(nb[i]));F[k][q]=1 if i<8 else -1
   if r>>i&1:selg[k][q]=F[k][q]
  groups.append(mask(mm))
 V=selg[0];sc=[mask(i for i,z in enumerate(f)if z) for f in selg]
 # g fixed throughout all three cores, via the two selected half-decks or the green root formula on b.
 g=[selg[1][i] or selg[2][i] for i in range(n)];a=[0]*n
 for i in range(n):
  if F[0][i]:
   a[i]=3*V[i]-2*F[0][i]-sum(V[j]for j in range(n) if D[i]>>j&1)
   g[i]=F[1][i]+F[2][i]-a[i]
  else:a[i]=F[1][i]+F[2][i]-g[i]
 w=[sum(f[i]for f in F)-3*(int(i==0)-int(i==1))+int(D[i]&1!=0)-int(D[i]&2!=0) for i in range(n)]
 assert vv==44 and sum(z*z for z in w)==18
 return F,selg,V,D,maps,groups,g,a,w
def listrows(tags):
 F,S,V,D,maps,groups,g,a,w=construct(tags);n=44; universe=range(n)
 def dot(v,M):return sum(v[j]for j in range(n)if M>>j&1)
 def sub(m):return [i for i in range(n)if m>>i&1]
 partial=[]
 for u,mm in enumerate(maps):
  poss=[[0]]+[[mask(mm[i]for i in pp+nn)for pp in combinations(range(8),t)if t==1 or cnt(nb[pp[0]]&nb[pp[1]])==1 for nn in combinations(range(8,16),t)if t==1 or cnt(nb[nn[0]]&nb[nn[1]])==1]for t in [1,2]]
  partial.append(sum(poss,[]))
 rows=[];rown=[]
 for i in universe:
  if i in (0,1):rr=[D[i]]
  else:
   ix=next(k for k in range(3)if F[k][i]);other=[k for k in range(3) if k!=ix];P=[]
   for k in other:
    poss=[M for M in partial[k] if (M&3)==(D[i]&3)]
    if k==0:poss=[M for M in poss if dot(V,M)==-a[i]]
    else:
     poss=[M for M in poss if dot(S[k],M)==-g[i]]
     if g[i]:poss=[M for M in poss if cnt(M)==2]
    P.append(poss)
   rr=[]
   for x,y in product(*P):
    M=x|y|D[i];ls=sub(M)
    rp=2-bool(M&1)-cnt(M&D[0]);rn=2-bool(M&2)-cnt(M&D[1])
    if rp!=rn or rp not in (0,1):continue
    if cnt(M)+rp>14:continue
    GG=[j for j in ls if g[j]]
    if g[i] and (F[1][i] or F[2][i]):
     if len(GG)>4 or any(g[j]==g[i] for j in GG):continue
    if not g[i] and (F[1][i] or F[2][i]):
     if len(GG)>6 or abs(sum(g[j]for j in GG))+len(GG)>6:continue
     # At an unselected positive (negative) parent vertex, its three opposite-sign g neighbors
     # are precisely in its own parent core; no other opposite-sign g site can be its neighbor.
     if any(g[j]==-F[ix][i] and not(F[ix][j]) for j in GG):continue
    if w[i] and sum(w[j]==w[i] for j in ls)>1:continue
    if any(cnt(M&D[j])+bool(M>>j&1)>2 for j in universe if j!=i):continue
    rr.append(M)
  rows.extend((i,M)for M in rr);rown.append(len(rr))
 return F,S,V,D,g,a,w,rows,rown
