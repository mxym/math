from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import cache
pairs=list(combinations(range(4),2))
def occ(b,k):return b>>k&1
def info(z):
 h,L,p,S,Q,X,Z,O=z;i=sum(S)+p;l=4-L.bit_count();return h,l,i,p,54-7*(2*l+i+p),Q.bit_count()
@cache
def named():
 Z=[]
 for h,L,p in product((0,2),range(16),range(2)):
  l=4-L.bit_count()
  for S in product(range(4),repeat=4):
   i=sum(S)+p;sc=54-7*(2*l+i+p)
   if sc not in (-2,5,12,19) or sc==19 and h!=0 or sc==-2 and (h,l)!=(0,4):continue
   o=i+(4 if h==0 else -3)
   if not 0<=o<=22-i:continue
   for Q in range(64):
    if any(occ(L,k)*occ(L,j)and not 3<=i-S[k]-S[j]+occ(Q,ki)<=4 for ki,(k,j)in enumerate(pairs)):continue
    X=tuple((8 if occ(L,k)else 1)-i+S[k]-sum(occ(Q,t)for t,jk in enumerate(pairs)if k in jk)for k in range(4))
    if min(X)<0 or max(X)>9:continue
    z=22-i-o-Q.bit_count()-sum(X)
    if 0<=z<=20 and (not p or z<=12):Z.append((h,L,p,S,Q,X,z,o))
 return Z
import itertools as IT
from collections import defaultdict,Counter
def invv(z):
 h,L,p,S,Q,X,Z,O=z
 return tuple([p,*S,*[occ(Q,k)for k in range(6)],*X,Z,O])
def ckcenter(wh):
 # wh = bin center index in p,S0..3,doubles0..5,single0..3,Xempty,O
 Z=[z for z in named()if invv(z)[wh]]
 gr=[[z for z in Z if z[0]==h]for h in [0,2]]
 cnt=[1,3,3,3,3,*[1]*6,9,9,9,9,20,24]
 def neigh():
  ka=0 if wh>=15 else 1 if wh>=11 else 2
  col=[False]*4 if ka==0 else [int(j==0)for j in range(4)]if ka==1 else [int(j<2)for j in range(4)]
  dlist=[2,3,4]if wh==16 else [1,2,3,4]if wh==15 else [0,1,2]if ka==1 else [0]
  for d in dlist:
   for p in range(min(1,d)+1):
    if ka and p or wh==15 and d==1 and not p:continue
    for S in product(range(4),repeat=4):
     if sum(S)+p!=d or any(s and (ka==2 or (ka==1 and j!=0))for j,s in enumerate(S)):continue
     for K in range(64):
      q=[occ(K,k)for k in range(6)]
      if any(v and (col[i]or col[j])for (i,j),v in zip(pairs,q)):continue
      X=[(0 if co else 4)-d+S[j]-sum(v for es,v in zip(pairs,q)if j in es) for j,co in enumerate(col)]
      if min(X)<0 or any(co and v for co,v in zip(col,X)):continue
      O=d-2 if wh==16 else d+2
      Y=14-p-sum(S)-sum(X)-sum(q)-O
      N=[p,*S,*q,*X,Y,O]
      if min(N)<0 or any(v>nn-(j==wh)for j,(v,nn)in enumerate(zip(N,cnt))):continue
      yield tuple(nn+3*(j==wh)-v for j,(nn,v)in enumerate(zip(cnt,N)))
 # pack each value in 7-bit digits, query addition w/o carries. Negative complement difference can borrow but cannot yield a legitimate sum in the 0..40 positive range unless every digit was nonnegative.
 def word(s):return sum(int(v)<<(7*j)for j,v in enumerate(s))
 a=[[word(invv(z))for z in g]for g in gr]
 h0pairs=Counter(x+y for x,y in IT.combinations_with_replacement(a[0],2))
 if wh==16:other=h0pairs
 else:other=Counter(x+y for x,y in product(*a))
 full=list(set(map(word,neigh())));st=Counter();ex=[]
 for n in full:
  for k,v in other.items():
   z0=h0pairs.get(n-k)
   if z0 is not None:st[n]+=v*z0;ex.append((n,k,n-k))
 print('center',wh,'groups',*map(len,a),'shapes',len(full),'pairwords',len(h0pairs),len(other),'alignments',sum(st.values()),'rows',len(st),flush=True)
 return gr,a,full,st,ex
def sfan():
 import itertools
 zz=[z for z in named()if z[3][0]>0]
 def vi(z):
  h,L,p,S,Q,X,Z,O=z
  return [p,*S,*[occ(Q,k)for k in range(6)],*X,Z,O]
 def key(z1,z2):return tuple(x+y for x,y in zip(vi(z1),vi(z2)))
 groups=[[z for z in zz if info(z)[0:2]==(0,2) and info(z)[4]==12],[z for z in zz if info(z)[0:2]==(0,3) and info(z)[4]==5],[z for z in zz if info(z)[0:2]==(2,0) and info(z)[3:5]==(0,5)],[z for z in zz if info(z)[0:2]==(2,0) and info(z)[3:5]==(1,5)]]
 goal=[1,6,3,3,3,*[1]*6,5,9,9,9,16,18]
 print('groups',list(map(len,groups)));m=defaultdict(list)
 for A,B in itertools.product(*groups[:2]):m[key(A,B)].append((A,B))
 sols=[]
 for C,D in itertools.product(*groups[2:]):
  w=key(C,D);w=tuple(a-b for a,b in zip(goal,w))
  for A,B in m.get(w,[]):sols.append((A,B,C,D))
 assert list(map(len,groups))==[3,7,32,32] and not sols
 print('S_native_4fans',len(sols))

def main():
 assert len(named())==479
 sfan()
 out={}
 for wh,rt in [(5,(2,0,0)),(11,(24,27,6)),(16,(1362,0,0)),(15,(1325,39105,714))]:
  gr,a,full,st,ex=ckcenter(wh)
  assert (len(full),sum(st.values()),len(st))==rt
  if not ex:continue
  J=defaultdict(list);K=defaultdict(list)
  for i,j in IT.combinations_with_replacement(range(len(a[0])),2):J[a[0][i]+a[0][j]].append((gr[0][i],gr[0][j]))
  for i,j in IT.product(range(len(a[0])),range(len(a[1]))):K[a[0][i]+a[1][j]].append((gr[0][i],gr[1][j]))
  sol=set()
  for n,k,g in ex:
   for (A,B),(C,D)in IT.product(J[g],K[k]):sol.add(tuple(sorted([A,B,C]))+(D,))
  types=Counter(tuple(sorted((info(z)[0],info(z)[1])for z in t))for t in sol)
  if wh==11:
   assert len(sol)==9 and types=={((0,1),(0,2),(0,4),(2,0)):9}
   for t in sol:
    assert sorted((info(z)[1],info(z)[4])for z in t)==[(0,5),(1,12),(2,12),(4,-2)]
   ok=[t for t in sol if all(not z[4] for z in t if info(z)[1]==4)]
   assert len(ok)==3 and all(next(z[5] for z in t if info(z)[1]==4)==(1,1,1,1)for t in ok)
  if wh==15:
   assert len(sol)==13035 and types=={((0,2),(0,3),(0,3),(2,0)):12516,((0,2),(0,2),(0,4),(2,0)):519}
  print('point-bin',wh,'distinct named signature quadruples',len(sol),'types',dict(types))
 print('PASS: all physical center classes covered; alignments are necessary, not constructions.')
if __name__=='__main__':main()
