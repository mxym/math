from itertools import combinations,permutations
from collections import Counter
def bits(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a-=b
def prep(cols):
 g=[sum(1<<(j+8)for j,v in enumerate(cols)if v>>i&1)for i in range(8)]+list(cols)
 pp=[(1<<i)|(1<<j)for i,j in combinations(range(8),2)if (g[i]&g[j]).bit_count()==1]
 nn=[(1<<i)|(1<<j)for i,j in combinations(range(8,16),2)if(g[i]&g[j]).bit_count()==1]
 assert len(pp)==len(nn)==8
 msk=lambda g,t:sum(1<<g[k] for k in bits(t))
 aut=[]
 for p in permutations(range(8)):
  cb=[msk(p,c)for c in cols]
  if set(cb)!=set(cols):continue
  r=p+tuple(cols.index(z)+8 for z in cb);aut.append(([pp.index(msk(r,t))for t in pp],[nn.index(msk(r,t))for t in nn]))
 return g,pp,nn,aut
def decks(cols):
 g,pp,nn,aut=prep(cols);seen=set();decks=[];stat=Counter()
 for pi in permutations(range(8)):
  if pi in seen:continue
  orb=set()
  for p,q in aut:
   y=[0]*8
   for i,j in enumerate(pi):y[p[i]]=q[j]
   orb.add(tuple(y))
  seen|=orb
  W=[a|nn[j] for a,j in zip(pp,pi)]
  if any((g[i]&z).bit_count()>2-(z>>i&1) for i in range(16)for z in W):continue
  rem={}
  for i in range(8):
   for j in range(8,16):
    ij=1<<i|1<<j;rem[ij]=2-(g[i]>>j&1)-sum(m&ij==ij for m in W)
  if min(rem.values())<0:continue
  w=tuple(W+[ij for ij,k in rem.items()if k>0]);stat[len(orb)]+=1;decks.append((w,pi))
 assert len(seen)==40320 and len(decks)==243 and sum(k*v for k,v in stat.items())==1820 and len(aut)==8
 print('orbits',len(decks),'labeled',sum(k*v for k,v in stat.items()),'group',len(aut),stat,flush=True)
 return decks
def data(g):
 sq=[(1<<a|1<<b|g[a]&g[b])for a,b in combinations(range(8),2) if (g[a]&g[b]).bit_count()==2]
 C=[]
 for s in sq:
  n=s
  for i in bits(s):n|=g[i]
  for x in bits(255&~n):
   for y in bits(g[x]&~n):
    e=1<<x|1<<y;C.append(((s&255)|(e&65280),(s&65280)|(e&255)))
 return C
def graph(g,C):
 G=[0]*len(C);fs={}
 for i,j in combinations(range(len(C)),2):
  p,n=C[i];q,r=C[j];ww=[(p&q,n&r),(n&r,p&q),(p&r,n&q),(n&q,p&r)]
  if any(t.bit_count()>2 for t,z in ww):continue
  if any((g[a]&g[b])&~z for t,z in ww if t.bit_count()==2 for a,b in [tuple(bits(t))]):continue
  if any(t.bit_count()==2 for t,z in ww):
   if not any(max((p&rr).bit_count(),(n&qq).bit_count())<=1 and all(g[a]&(n&rr)==n&rr for a in bits(p&qq)) for qq,rr in ((q,r),(r,q))):continue
  fs[i,j]=[(t,ix,ix^int(k>=2))for k,(t,z)in enumerate(ww)if t.bit_count()==2 for ix in [int(k%2==0)]]
  G[i]|=1<<j;G[j]|=1<<i
 return G,fs
def dump(cols):
 g,p,n,a=prep(cols);C=data(g);G,fs=graph(g,C);ds=decks(cols)
 with open('deckinput_full.txt','w')as o:
  print(*[z for v in C for z in v],file=o);print(*G,file=o);print(len(ds),file=o)
  for w,pi in ds:
   counts=[]
   for i in range(8):
    for j in range(8,16):
     ij=1<<i|1<<j;counts.extend([ij]*(2-(g[i]>>j&1)-sum(z&ij==ij for z in w[:8])))
   assert len(counts)==64;print(*w[:8],*counts,file=o)

def layouts():
 cols=(43,86,89,101,149,172,178,202);g,*_=prep(cols);cand=data(g)
 fs=[]
 from collections import Counter
 for (p,n) in cand:
  plus=p&255;minus=n&65280;ep=n&255;en=p&65280
  arr=list(bits(plus))+list(bits(minus))+list(bits(ep))+list(bits(en))
  tab=set()
  for qp,qn in cand:
   # f-plus e positions mapped to distinct g-minus sites; agreement signs unchanged
   a=tuple(bits(qp&255));b=tuple(bits(qn&65280));c=tuple(bits(qp&65280));d=tuple(bits(qn&255))
   for v in [a,a[::-1]]:
    for w in [b,b[::-1]]:
     order=v+w+c+d;S=sum(1<<z for z in order)
     covers=[tuple(sorted(sum(1<<arr[k] for k,i in enumerate(order)if g[y]>>i&1)for y in range(lo,lo+8)if S>>y&1==0)) for lo in (0,8)]
     tab.add(tuple(covers))
  fs.append(sorted(tab))
 assert len(fs)==48 and all(len(t)==9 for t in fs)
 assert all(max(v.count(0) for v in pair)<=1 for t in fs for pair in t)
 print('48 signed candidates, nine external trace profiles on each, at most one null trace on each private shore.')
 with open('singleinput.txt','w')as o:
  print(*g,file=o)
  for (p,n),ls in zip(cand,fs):
   print(p,n,len(ls),file=o)
   for a,b in ls:print(*a,*b,file=o)

if __name__=="__main__":dump((43,86,89,101,149,172,178,202));layouts()
