from gframes import *
from collections import Counter,defaultdict
def getsig(f):
 H=graph(f);M=2+12*np.eye(28,dtype=int)-H-H@H;d=H[21:,21:];es=sorted((i,j) for i,j in pairs if d[i,j]);p=sum((list(s) for s in es),[])+list(np.flatnonzero(d.sum(1)==0));ds=H[np.array(p)+21,:21]
 h=tuple(sum(sum(x[7*j+1:7*j+5])==2 for j in range(3)) for x in ds)
 near=tuple(int(sum(x[7*j+1:7*j+5].sum() for j in range(3))) for x in ds)
 return h,near
def forcing(Q,H,lg):
 # H ordered two matching edges then 3 isolated; Q=11 marks (after canonical physical D normalization)
 k=[m.bit_count() for m in Q];cc=[sum((m>>t&1)<<i for i,m in enumerate(Q)) for t in range(7)]
 F=[0]*11;ban=[0]*11
 def ed(i,j,force):
  bag=F if force else ban;bag[i]|=1<<j;bag[j]|=1<<i
 for t in range(7):
  b=[i for i,m in enumerate(Q) if m>>t&1];d=int(t<4)
  c=[i for i in b if d and Q[i]>>(t^1)&1];assert len(c)<=1
  # require B-edge among b for a marked x; there is room for at most one edge in this neighbourhood.
  need=H[t]-2+2*d-len(c)
  if need>1 or need==1 and len(b)-len(c)<2:return
  if c:
   for i in b:
    if i!=c[0]:ed(i,c[0],False)
  if need==1 and len(b)-len(c)==2:
   i,j=[i for i in b if i not in c];ed(i,j,True)
 # At pi,pj all unpaired D marks deposit, precluding extra triangle mates in B.
 for i,j in combinations(range(11),2):
  h=(Q[i]&Q[j]).bit_count()
  if h>=3:return
  if h==2:ed(i,j,False)
 for i in range(11):
  if F[i]&ban[i] or F[i].bit_count()>k[i] or ((~ban[i])&2047&~(1<<i)).bit_count()<k[i]:return
  for j in range(i):
   n=(F[i]&F[j]).bit_count()+(Q[i]&Q[j]).bit_count()
   if n+int(F[i]>>j&1)>2:return
 return F,ban
if __name__=='__main__':
 src=[tuple(map(int,s.split())) for s in open('canon2.txt')];meta=[getsig(f) if max(graph(f)[21:,21:].sum(1))==1 else None for f in src];P=Counter();N=Counter();C=Counter()
 for s in open('bcanon.in'):
  v=list(map(int,s.split()));i=v[0];b=v[1:12];h,r=meta[i]
  if min(r[:4])<3 or max(r[:4])>5:continue
  a=h[:4].count(2);N[i]+=1;g=forcing(b,h,v[13:]);P[i]+=int(g is not None);C[a, int(g is not None)]+=1
 print(C);print('sources',len(N),'surviving',sum(bool(v) for v in P.values()));print('hist',Counter((meta[i][0][:4].count(2), bool(P[i])) for i in P))

