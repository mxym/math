"""Contradiction for nonadjacent outside caps of a punctured grid opposite twelve cubic vertices in SRG(99,14,1,2). Standard Python 3; integer/set enumeration only."""
import itertools as it,sys
from collections import Counter
Xpos=[(0,),(1,),(2,),(3,),(0,3),(0,1),(0,2),(3,1),(3,2)]
Zpair=[(-1,i)for i in range(4)]+[(0,3),(0,1),(0,2),(3,1),(3,2)]
def ed(W,i,j):W[i]|=1<<j;W[j]|=1<<i
def ok(W,V=None):
 return all((W[i]&W[j]).bit_count()+(W[i]>>j&1)<=2 for i in (range(len(W))if V is None else V)for j in range(i))
def frame(i,j,xa,xb):
 W=[0]*35
 ed(W,18,19);ed(W,21,24);ed(W,9+i,13+j)
 for r in range(4):
  ed(W,21+r,18+r//2);ed(W,21+r,27+3*(r%2));ed(W,18,9+r);ed(W,19,13+r)
  if r<2:ed(W,20,9+r);ed(W,20,13+r);ed(W,9+r,13+r);ed(W,9+r,11+r);ed(W,13+r,15+r)
 for r,(_,h)in enumerate(Zpair):
  if r<4:ed(W,17,r)
  for x in Xpos[r]:ed(W,r,21+x)
 ed(W,22,13+xb);ed(W,23,9+xa)
 for d in (18,19):ed(W,17,d)
 for k in range(6):
  ed(W,25+k,18+k%3)
  for l in range(k):
   if k//3==l//3 or k%3==l%3:ed(W,25+k,25+l)
 for y,p in enumerate((25,28,26,29),31):ed(W,y,20);ed(W,y,p)
 return W
def choices(W,side,i):
 base=9+4*side;ds=[2-sum(x//2==side for x in v)-(k<4) for k,v in enumerate(Xpos)];assert sum(ds)==7
 remain=[2-(h==i)for h in range(4)];S=[]
 def rec(k):
  if k==9:yield tuple(S);return
  for z in it.combinations([v for v in range(4)if remain[v]],ds[k]):
   if len(z)==2 and (W[base+z[0]]>>(base+z[1])&1):continue
   for v in z:remain[v]-=1
   S.append(sum(1<<(base+v)for v in z));yield from rec(k+1);S.pop()
   for v in z:remain[v]+=1
 for Q in rec(0):
  M=W.copy()
  for k,vv in enumerate(Q):
   M[k]|=vv
   for u in range(4):
    if vv>>(u+base)&1:M[base+u]|=1<<k
  if ok(M):yield M
REPS=[]
def trial(i,j,xa,xb,ctr,run):
 W=frame(i,j,xa,xb)
 if not ok(W):return
 aa=list(choices(W,0,i));bb=list(choices(W,1,j));ctr['a']+=len(aa);ctr['b']+=len(bb);ctr['prod']+=len(aa)*len(bb)
 for A in aa:
  for B in bb:
   U=[a|b for a,b in zip(A,B)]
   if not ok(U):continue
   ctr['Z']+=1
   # c cannot have hidden common neighbors with a Z site outside the four known Y
   want=[2-(U[z]>>20&1)-(U[z]&U[20]).bit_count() for z in range(18)]
   if sum(want)!=16 or min(want)<0:continue
   ctr['quota']+=1
   heavy=(9,10,13,14,17)
   if any((U[z]&U[q]).bit_count()+(U[z]>>q&1)!=2 for z,q in it.combinations(heavy,2)):continue
   ctr['heavy']+=1
   REPS.append((i,j,xa,xb,[tuple(k for k in range(8)if U[z]>>(9+k)&1)for z in range(9)]))
   if run and extend(U,want,ctr):ctr['yes']+=1
def extend(U,r,ctr):
 def ix(a):
  while a:
   b=a&-a;yield b.bit_length()-1;a^=b
 K=[[2-((U[i]>>j)&1)-(U[i]&U[j]).bit_count()for j in range(35)]for i in range(35)]
 menus=[]
 pool=[i for i in range(18)if r[i] and not (U[i]>>20&1)]
 for yi in range(4):
  y=31+yi;pc=yi//2;ls=[]
  for Z in it.combinations(pool,4):
   mask=sum(1<<z for z in Z);n=[sum((U[z]>>(18+d))&1 for z in Z)for d in range(2)]
   low=[2-int(pc==d)-n[d]for d in range(2)]
   if sorted(low)!=[0,1]:continue
   if any(K[u][v]<1 for u,v in it.combinations(Z,2))or any(K[u][v]<1 for u in Z for v in ix(U[y])):continue
   if any((mask&U[j]).bit_count()+int(j in Z)>K[y][j]for j in range(35)if y!=j):continue
   ls.append((Z,mask,low.index(1)))
  if not ls:return False
  menus.append(ls)
 ctr['allYlocal']+=1
 def rec(i,M,rem,low):
  if i==4:
   if low!=[2,2]or any(rem):return False
   ctr['beforeXY']+=1
   ctr['pickY']+=1
   return True
  y=i+31
  for Z,mask,col in menus[i]:
   if low[col]>=2 or any(rem[u]==0 for u in Z):continue
   N=M.copy();N[y]|=mask
   for u in Z:N[u]|=1<<y
   if not ok(N):continue
   rr=rem.copy()
   for u in Z:rr[u]-=1
   ll=low.copy();ll[col]+=1
   if rec(i+1,N,rr,ll):return True
  return False
 return rec(0,U,r,[0,0])
def main():
 i=2;ctr=Counter()
 for j in range(4):
  if i<2 and j<2:continue
  for xa,xb in it.product((2,3),repeat=2):trial(i,j,xa,xb,ctr,1)
 for q in REPS:print('REP',q,flush=True)
 print('TOTAL',dict(ctr),flush=True)
 assert (ctr['prod'],ctr['Z'],ctr['heavy'],ctr['allYlocal'],ctr['beforeXY'])==(3200,1426,9,9,0)
if __name__=='__main__':main()
