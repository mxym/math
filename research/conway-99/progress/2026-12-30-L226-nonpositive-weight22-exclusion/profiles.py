from itertools import combinations,combinations_with_replacement,product
from collections import Counter
import sys,math
cs=tuple(range(4)); pairs=list(combinations(cs,2)); masks=[(1<<i)|(1<<j) for i,j in pairs]
def cases():
 for g in range(16):
  u=g.bit_count()
  for ps in combinations_with_replacement(range(6),7-u):
    freq=Counter(ps)
    if any(freq[j]>(1 if (x-y)%2==0 else 3)for j,(x,y) in enumerate(pairs)):continue
    s=tuple(sorted(masks[j] for j in ps));bare=(g,s)
    clr=[4+u-((g>>(i+2)%4)&1)+sum(m>>i&1 for m in s)for i in cs]
    if max(clr)>11:continue
    def rot(m,k,d): return sum((1<<((k+d*j)%4))for j in cs if m>>j&1)
    if any((rot(g,k,d),tuple(sorted(rot(m,k,d)for m in s)))<bare for k in cs for d in [-1,1]):continue
    yield g,s
if __name__=='__main__'and len(sys.argv)==1: print('patterns',len(list(cases())))
def lp(g,far):
 import numpy as np
 from scipy.sparse import csc_matrix
 from scipy.optimize import linprog
 # points 0..3 leaves of cyclic edges; next zero/one per wing; last are far I
 tags=[('l',c)for c in cs]+[('v',c)for c in cs if g>>c&1]+[('f',j)for j in range(len(far))]
 assert len(tags)==11
 names={a:j for j,a in enumerate(tags)}
 M=[15 if lab=='l' else (15^(1<<((c+2)%4)) if lab=='v' else far[c]) for lab,c in tags]
 cornerN=[(1<<c)|(1<<((c-1)%4))|((1<<names['v',c]) if ('v',c) in names else 0)for c in cs]
 def pos(c,i):return int((c-i)%2==1)
 def neg(c,i):return int(c==(i+2)%4)
 caps=[[int(cornerN[c]>>v&1)for c in cs]for v in range(11)]
 obs={}
 def row(k,t):
    if k in obs:assert obs[k][1]==t;return obs[k][0]
    i=len(obs);obs[k]=(i,t);return i
 tgt=[]
 for v,ms in enumerate(M):
    for i in cs:
      # ordinary b-negative neighbors; negative vertices see d_pos; zero vertices see 4+d_pos; subtract the known negative corner
      need=4*(1-(ms>>i&1))+sum(caps[v][c]*(pos(c,i)-neg(c,i)) for c in cs)
      row(('weight',v,i),need)
    row(('triple',v),6-sum(int(caps[v][c] and cornerN[c].bit_count()==3)for c in cs))
 for v in range(11):
    for c in cs:row(('root',v,c),2-caps[v][c]-sum(caps[v][a]for a in ((c-1)%4,(c+1)%4)))
 for v,t in combinations(range(11),2):
    row(('pair',v,t),2-sum((mask>>v)&(mask>>t)&1 for mask in cornerN))
 for c in cs:
    row(('wing',c),6+((g>>c)&1))
    row(('wing3',c),4-3*(g>>c&1)-(g>>((c-1)%4)&1)-(g>>((c+1)%4)&1))
    for e in ((c+1)%4,(c+2)%4):row(('sp',c,e),1)
 for e in cs:row(('farL',e),10)
 for e,f in combinations(cs,2):row(('farLL',e,f),1 if (e-f)%2 else 2)
 row(('far',),66-4-24-g.bit_count())
 # shape constraints: every b on a positive wing sees in its five ordinary negatives i_c sites of I. E splits only among 2 or 4 seats; enforce in second stage.
 U=[];colrows=[]; bounds=[]
 for weight in [2,3]:
  for S in combinations(range(11),weight):
    mask=sum(1<<v for v in S);l=mask&15
    pr=list(combinations(S,2)); rl=[obs['pair',v,t][0]for v,t in pr]
    if any(obs['pair',v,t][1]<=0 for v,t in pr):continue
    if weight==3:rl += [obs['triple',v][0] for v in S]
    items=[]
    # far B all b zero; candidate v cannot see more corner-wing stations than its common-neighbor quota.
    if all(not(('v',c) in names and (mask>>names['v',c]&1) and ((l>>c&1)+(l>>((c-1)%4)&1)==2))for c in cs):
       ll=[e for e in cs if l>>e&1]
       items.append((['far'],[obs['far',][0]]+[obs['farL',e][0]for e in ll]+[obs['farLL',e,f][0] for e,f in combinations(ll,2)]))
    for c in cs:
       if l.bit_count()>1 or l&(1<<c|1<<((c-1)%4)):continue
       # physical ordinary tip: its sole adjacent corner is c and at most one transversal leaf. Cross-wing I and leaf capacities, including the two common-neighbor limit.
       if any((cornerN[a]&mask).bit_count()+int(c!=a and (c-a)%2)> (1 if c==a else 2) for a in cs):continue
       for i in cs:
         if i==(c+2)%4:continue
         if l and i!=next((a for a in cs if (c-a)%2 and ((l>>(a%4)&1) or (l>>((a-1)%4)&1))),-1):continue
         k=sum(M[v]>>i&1 for v in S)
         if k>pos(c,i):continue
         if any(obs['weight',v,i][1]<=0 for v in S):continue
         tube=[obs['wing',c][0]]+[obs['root',v,c][0]for v in S]+[obs['weight',v,i][0]for v in S]
         if weight==3:tube.append(obs['wing3',c][0])
         if l:tube.append(obs['sp',c,l.bit_length()-1][0])
         items.append(([c,i],tube))
    for lab,extra in items:
       colrows.append(rl+extra);U.append((S,lab));bounds.append((0,1 if weight==3 else 2))
 rr=[];cc=[]
 for j,k in enumerate(colrows):rr+=k;cc+=[j]*len(k)
 aeq=csc_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(obs),len(U)))
 inequalities=[];brhs=[]
 def ub(v,k):inequalities.append(v);brhs.append(k)
 one=np.ones(len(U))
 def v(c,i):return np.array([int(lab==[c,i]) for S,lab in U],float)
 for S in combinations(range(11),3):
   csame=sum(mask==sum(1<<t for t in S)for mask in cornerN)
   ub(np.array([int(T==S)for T,lab in U],float),1-csame)
 for t,u in combinations(range(11),2):
   for c in cs:
     cnt=sum((cornerN[a]>>t)&(cornerN[a]>>u)&1 for a in ((c-1)%4,(c+1)%4))
     ub(np.array([int(lab[0]==c and t in S and u in S) for S,lab in U],float),1-cnt)
 a=[v(c,c) for c in cs]
 for c in cs:
   ic=g>>c&1
   ub(a[c],4-ic);ub(-a[c],-ic)
   for i in [(c-1)%4,(c+1)%4]:ub(v(c,i),5-ic);ub(-v(c,i),-(1+ic))
   if c<2:
     r=far.count((1<<((c-1)%4))|(1<<((c+1)%4)))
     ub(a[c]+a[c+2],6-r);ub(-a[c]-a[c+2],r-3)
 for c in cs:
   i=(c+1)%4
   alpha=5+(g>>c&1);beta=5+(g>>i&1);z=a[c]+v(c,i);p=a[i]+v(i,c);k=far.count(1<<i|1<<c)
   ub(-z+p,1-alpha+beta);ub(-p+z,1-beta+alpha)
   ub(-z-p,10-k-alpha-beta)
   if k==3:ub(z,alpha-3);ub(p,beta-3)
 EQB=np.array([x[1]for x in obs.values()],int);UB=np.array(brhs,int);C=np.array([y for x,y in bounds],int)
 from scipy.sparse import vstack
 rows=vstack([aeq,csc_matrix(inequalities)]).tocsr();G=np.r_[EQB,UB];Q=len(EQB)
 return rows.astype(np.int64),G,Q,C
