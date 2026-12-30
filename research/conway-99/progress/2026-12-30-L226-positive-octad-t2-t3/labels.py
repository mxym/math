from profiles import *
import numpy as np
from scipy.sparse import csc_matrix
from scipy.optimize import linprog
import sys
# all E have independent signs; no pair shares >2.
def model(D):
 t,C,fi,ey=D;nI=18+t
 # groups EXCLUDING named E,corners,leaves; role c ordinary,4 far
 G=[]; E=[]
 for c,(tc,S,q,one,_)in enumerate(C):
  for m in S:E.append((c,m,1 if m==0 else -1))
  G+=[(c,1<<i,0,j)for i,j in enumerate(one)if j]+[(c,15^(1<<((c+2)%4)),-2,q)]
 for f,x in zip(P,fi):
  if x:G.append((4,f,-2,x))
 for c,num in enumerate(ey):
  E.extend([(4,1<<c,-1)]*num)
 G.append((4,0,0,51-sum(fi)-sum(ey)));assert sum(x[3]for x in G)+8+len(E)==99 and len(E)==8
 # no leaf adjacent to any nonzero-W site, except possible another negative leaf? negative slots used, all four leaves not adjacent by codegree
 nL=8
 assert sum(s==1 for c,m,s in E)==t
 edge=lambda c,i:int(c<4 and ((c-i)%2==1))
 nega=lambda c,i:int(c<4 and c==(i+2)%4)
 pe=lambda c,i:int(c<4 and ((c-i)%2==1))
 rows=[];target=[]
 def add(k):rows.append([]);target.append(k);return len(rows)-1
 # remaining E-pair targets considering corners. leaves blind. each unordered E-pair is shared by exactly 2 vertices.
 pairs={(i,j):add(2-int(E[i][0]==E[j][0]<4)) for i,j in combinations(range(8),2)}
 org=[add(x[3]) for x in G];eeI=[add(6 if s==1 else 2)for c,m,s in E]
 ew=[[add(4*(1-(m>>i&1))+pe(c,i)-nega(c,i))for i in cs]for c,m,s in E]
 # for named E point y & corner c, count common neighbors in Vc using two actual adjacent corners (only if y near), no leaf adjacent E.
 cw=[[add(2-int(c==k)-edge(c,k)) for k in cs] for c,m,s in E]
 # individual role directions by type; precise I distribution by PP/PM/none, minus leaves (all blind) and corners (none)
 ipps=add(4*t-8);ipms=add(16-2*t);ibls=add(6-t)
 opts=[];hi=[]
 for a,(c,m,w,ng) in enumerate(G):
  for z in [()]+list(pairs):
   k=len(z);sig=sum(E[i][2]for i in z)
   if w==-2 and sig<0:continue
   if any(sum(E[y][1]>>i&1 for y in z)>4*(1-(m>>i&1))+pe(c,i)-nega(c,i) for i in cs):continue
   # Root y's degree constraints vs corners: common-neighbor quota if c~k from center and E labels. Root c to exterior i double check known.
   if any(sum(E[i][0]==h for i in z)+edge(c,h)>2-int(c==h) for h in cs):continue
   # when c==h ordinary tip may see at most ONE E of the same wing (its mate).
   # Pair *inside* named corner&EE can have at most two common neighbors; c is their common neighbor if both E near c.
   # Zero-E class I has only one I neighbor when two positive E-neighbors, otherwise none.
   dI=(8+4*w+sig)//2 # AW=-8-4w
   if dI<0:continue
   # cap corner of w==0 may itself have >0 I slots but is not I
   jj=len(opts);opts.append((a,z));h=ng
   wrows=[org[a]]
   if k:wrows+=[pairs[z]]
   if w==-2:wrows.append(ibls if not k else ipps if sig==2 else ipms)
   if k:h=min(h,target[pairs[z]])
   for y in z:
    if w==-2:wrows.append(eeI[y])
    wrows += [ew[y][i]for i in cs if m>>i&1]
    if c<4:wrows.append(cw[y][c])
   for j in wrows:rows[j].append(jj)
   hi.append(h)
 A=csc_matrix(([1]*sum(map(len,rows)),([i for i,l in enumerate(rows)for j in l],[j for l in rows for j in l])),shape=(len(rows),len(opts)))
 return A,np.array(target),hi,G,E,opts
