"""Exact, finite signed-moment witnesses for every canonical scalar H+B chart."""
from anchor_verify import read
from pathlib import Path
from collections import Counter,defaultdict
from ast import literal_eval
L,R=read('pair-11.txt')
adj=[[int(i!=j and (i<3 and j<3 or i<3<=j and i==(j-3)%18//6 or j<3<=i and j==(i-3)%18//6 or min(i,j)>=3 and (i-3)//18==(j-3)//18 and (L,R)[(i-3)//18][4][(i-3)%18][(j-3)%18]))for j in range(39)]for i in range(39)]
def side(S,ax):
 ans=[]
 for t in S[3]:
  sh=tuple(sum(x//6==i for x in t)for i in range(3))
  h=sum((ax//7**j%7)*sum(w[x]for x in t)for j,w in enumerate(S[1]))%7
  ans.append((t,sh,h))
 return ans
B=defaultdict(list)
for l in Path('pair-11h1.orbits').read_text().splitlines():
 a,b=map(int,l.split()[2:])
 if b not in B:
  d=defaultdict(list)
  for t,sh,h in side(R,b):d[sh,h].append(t)
  B[b]=d
count=Counter();limits=Counter();out=[]
for raw in Path('sparse11-certs.txt').read_text().splitlines():
 cid,a,b,sc,s,c,fSum,exp=literal_eval(raw)
 expected=sum(1 for x in out)
 assert cid==expected and ('rep -1 %d %d'%(a,b))==Path('pair-11h1.orbits').read_text().splitlines()[cid]
 t=(sum(s)-9*c)//7;assert 7*t==sum(s)-9*c
 v0=[3*s[i]-sum(row[j]*s[j]for j in range(39))+c for i,row in enumerate(adj)];assert all(v%7==0 for v in v0);fo=[v//7 for v in v0]
 fSum2=-11*t-sum(fo);assert fSum2==fSum
 N=(7*sum(s[i]*(v0[i]-c)for i in range(39))+2*sum(s)**2-22*c*sum(s)+99*c*c)
 assert N%49==0;E=N//49-sum(n*n for n in fo)
 D=[-2*t-4*fo[i]-sum(row[j]*fo[j]for j in range(39))for i,row in enumerate(adj)];assert D==exp and sum(D)==6*fSum
 hs=Counter()
 for tx,sh,h in side(L,a):
  sx=c-sum(s[3+i]for i in tx)
  for ty in B[b][tuple(2-v for v in sh),-h%7]:
   z=sx-sum(s[21+j]for j in ty);assert not z%7;hs[z//7]+=1
 assert E<=18 and E%2==fSum%2==0 and max(map(abs,hs))<=3
 l1min=(sum(map(abs,D))+5)//6
 minP=max(0,(sum(max(i,0)for i in D)+5)//6);minN=max(0,(sum(max(-i,0)for i in D)+5)//6)
 # If all individual words are unit or zero, the population is forced. If absolute old marginals force equality in energy >= sumabs, it is also forced.
 unit=max(map(abs,hs))<=1 or l1min>E-2
 if unit:nP,nN=(E+fSum)//2,(E-fSum)//2
 else:nP,nN=-1,-1
 out.append((cid,a,b,E,fSum,minP,minN,nP,nN,[(v,hs[v])for v in sorted(hs)]));count[E,abs(fSum),unit]+=1;limits[(min(abs(nP),abs(nN)) if unit else -1)]+=1
print('energy, absolute signed mass, unit forced:',sorted(count.items()),flush=True);print('size of smaller sign class (or -1)',sorted(limits.items()),flush=True)
Path('sparse-edge-classes.txt').write_text(''.join(str(x)+'\n'for x in out))
