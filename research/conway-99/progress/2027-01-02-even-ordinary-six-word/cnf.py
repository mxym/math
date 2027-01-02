from itertools import combinations,product
from pathlib import Path
import sys,json,time,math
no230=int(sys.argv[1])if len(sys.argv)>1 else 0
cross=int(sys.argv[2])if len(sys.argv)>2 else 0;budget=0
V=[];label=[]
for side in (0,3):
 for i,j in combinations(range(side,side+3),2):
  for a in (1,-1):
   v=[0]*6;v[i]=v[j]=a;V.append(v);label.append((i,j,a,a))
for i,j in product(range(3),range(3,6)):
 for a,b in product((1,-1),repeat=2):
  v=[0]*6;v[i]=a;v[j]=b;V.append(v);label.append((i,j,a,b))
Z=[]
for i,j,s in product(range(3),range(3,6),(1,-1)):
 w=[(sum(v[:3])-2*v[i]+s*(sum(v[3:])-2*v[j]))//2 for v in V]
 assert all(x in(-1,0,1)for x in w)and w.count(1)==w.count(-1)==11;Z.append(w)
E=[];adj=[[0]*48 for _ in range(48)];C=[];n=0
for i,j in combinations(range(48),2):
 if any(a*b>0 for a,b in zip(V[i],V[j]))or(no230 and any(w[i]==w[j] and w[i]for w in Z)):continue
 E.append((i,j));n+=1;adj[i][j]=adj[j][i]=n
 a,b,x,y=label[i];c,d,z,t=label[j]
 if (a,b)==(c,d)and a<3<=b:
  assert x==-z and y==-t;C.append([n])
def var():
 global n
 n+=1;return n
# implication-only truncated unary prefix counter; a true literal increases the count.
# Guard g makes the atmost conditional on g being false.
def atmost(L,b,g=0):
 def put(c):C.append(([g]if g else [])+c)
 if b<0:put([]);return
 if b>=len(L):return
 if b==0:
  for x in L:put([-x])
  return
 if math.comb(len(L),b+1)<=180:
  for c in combinations(L,b+1):put([-x for x in c])
  return
 prev=[]
 for i,x in enumerate(L):
  if not i:prev=[x];continue
  cur=[var()for _ in range(min(i+1,b+1))]
  put([-x,cur[0]])
  for k,s in enumerate(prev):
   if k<len(cur):put([-s,cur[k]])
   if k+1<len(cur):put([-s,-x,cur[k+1]])
  prev=cur
 put([-prev[b]])
def atleast(L,b):atmost([-x for x in L],len(L)-b)
def equal(L,b):atleast(L,b);atmost(L,b)
def neighbors(x,s):return [adj[x][y]for y in s if adj[x][y]]
H={};B={}
for f in range(6):
 p=[i for i,v in enumerate(V)if v[f]==1];q=[i for i,v in enumerate(V)if v[f]==-1];S=set(p+q)
 for x in range(48):
  if x in S:equal(neighbors(x,q if V[x][f]>0 else p),4);continue
  l,h=var(),var();H[x,f]=h;B[x,f]=l;C.append([-h,l])
  for L in (neighbors(x,p),neighbors(x,q)):
   C.append([-l,*L])
   for y in L:C.append([-y,l])
   for a,b in combinations(L,2):C.append([-a,-b,h])
   if len(L)<2:C.append([-h])
   else:
    for i in range(len(L)):C.append([-h,*L[:i],*L[i+1:]])
   for a,b,c in combinations(L,3):C.append([-a,-b,-c])
 out=[x for x in range(48)if x not in S]
 atmost([H[x,f]for x in out],8);atmost([-B[x,f]for x in out],11)
 for x,y in combinations(out,2):
  if adj[x][y]:C.append([-adj[x][y],-H[x,f],-H[y,f]])
 for x in S:
  L=[]
  for y in out:
   if adj[x][y]:
    z=var();C.append([-adj[x][y],-H[y,f],z]);L.append(z)
  atmost(L,2)
for x in range(48):atmost([q for q in adj[x]if q],14)
# Common-neighbour indicators, exact when used also for the actual same-shore ordinary lower bound.
for i,j in combinations(range(48),2):
 T={}
 for x in range(48):
  a,b=adj[i][x],adj[j][x]
  if a and b:
   z=var();C.extend([[-a,-b,z],[-z,a],[-z,b]]);T[x]=z
 atmost(list(T.values())+([adj[i][j]]if adj[i][j]else[]),2)
 for k in range(6):
  if V[i][k]!=0 and V[i][k]==V[j][k]:
   C.append([z for x,z in T.items()if V[x][k]==-V[i][k]])
# Every 022 has at most two edges per shore. Count its known exterior height excess together with 5e.
for w in Z:
 p=[i for i in range(48)if w[i]==1];q=[i for i in range(48)if w[i]==-1];S=set(p+q)
 pp=[adj[i][j]for i,j in combinations(p,2)if adj[i][j]]
 qq=[adj[i][j]for i,j in combinations(q,2)if adj[i][j]]
 atmost(pp,2);atmost(qq,2)
 if not budget:continue
 excess=pp*5
 for x in range(48):
  if x in S:continue
  L=neighbors(x,p);b=var();C.append([b,*L]);excess.append(b)
  for h in range(3,min(7,len(L))+1):
   q0=var();atmost(L,h-1,q0);excess.extend([q0]*(h-2))
 atmost(excess,11)
# Optionally use the already proved two-edge height range in the extra no226 palette.
if cross:
 for f,g in product(range(3),range(3,6)):
  L=[]
  for k,(i,j)in enumerate(E,1):L.extend([k]*(int(bool(V[i][f])and bool(V[j][g]))+int(bool(V[j][f])and bool(V[i][g]))))
  atmost(L,40);atleast(L,36)
out=Path(f'sixword-compact-{no230}-{cross}.cnf')
out.write_text(f'p cnf {n} {len(C)}\n'+'\n'.join(' '.join(map(str,c))+' 0'for c in C)+'\n')
print('CNF',len(E),n,len(C),flush=True)
