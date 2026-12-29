import itertools as it,sys,collections,functools
from pathlib import Path
def getperms():
 perms=[]
 for p in it.permutations(range(3)):
  for s in it.product(range(2),repeat=4):
   seq=[2*p[i]+(j^s[i]) for i in range(3)for j in [0,1]]+[6+s[3],7-s[3]]
   perms.append([sum(1<<seq[i] for i in range(8)if m>>i&1)for m in range(256)])
 return perms
PERM=getperms();E=[3,12,48]
def parse(l):
 b,f=l[2:].split(' F ');B=list(map(int,b.split()));F=[tuple(map(int,y.split(',')))for y in f.split()]
 return B,F
def conf(B,F):
 comps=sorted((tuple(sorted(B[k] for k in x))for x in F if not any(i==x[0] and y!=x for y in F for i in y) and not any(i==x[1] and y!=x for y in F for i in y)))
 inds=set(it.chain.from_iterable(F));deg=collections.Counter(it.chain.from_iterable(F))
 mid=[i for i,n in deg.items()if n==2]
 p3=() if not mid else (B[mid[0]],*sorted(B[j] for edge in F if mid[0] in edge for j in edge if j!=mid[0]))
 return tuple(sorted(B[i]for i in range(19)if i not in inds)),tuple(comps),tuple(p3)
def compnorm(cc):
 a,b,c=cc
 return min((len(a),*sorted(p[i]for i in a),*sorted(256*min(p[i],p[j])+max(p[i],p[j])for i,j in b),*((p[c[0]],*sorted((p[z]for z in c[1:])))if c else ()))for p in PERM)
def read():
 seen=set();out=[]
 for l in open('boards127raw.txt'):
  B,F=parse(l); cc=conf(B,F); norm=compnorm(cc)
  if norm not in seen:seen.add(norm);out.append((B,F))
 return out
def graph(B,F):
 g=[0]*27
 def edge(i,j):g[i]|=1<<j;g[j]|=1<<i
 for e in E:edge((e&-e).bit_length()-1,e.bit_length()-1)
 for i,j in F:edge(8+i,8+j)
 for i,b in enumerate(B):
  for j in bits(b):edge(8+i,j)
 return g
def bits(m):
 while m:
  b=m&-m;yield b.bit_length()-1;m-=b
def orders(g,V):
 es=sorted((i,j)for i in V for j in V if i<j and g[i]>>j&1);iso=sorted(set(V)-set(it.chain.from_iterable(es)));assert len(es)==2 and len(iso)==2
 return [tuple(it.chain.from_iterable(p))+t for p0 in it.permutations(es) for p in it.product(*[(z,z[::-1])for z in p0])for t in it.permutations(iso)]
def oriented(g,e,inv):
 ee=tuple(bits(e));x,y=ee
 U=[i for i in range(8)if i not in ee];K=[i for i in range(8,27)if not((g[i]&e))];h=list(bits(g[x]&g[y]));assert len(h)==1
 if inv:U,K=K,U
 oa=orders(g,U);ob=orders(g,K);book={}
 for z in oa:
  for zz in ob:
   inds=z+zz+tuple(h);sub=[g[i]for i in inds]
   # adjacency inside anonymous 6+6+hat; includes each party's two matching edges.
   k=tuple(sum((gg>>v&1)<<j for j,v in enumerate(inds))for gg in sub)
   if not book or k<=next(iter(book)):
    if not book or k<next(iter(book)):book.clear();book[k]=[]
    book[k].append(tuple(inds))
 key,order=next(iter(book.items()))
 return key,[(x,y)+o for o in order]+[(y,x)+o for o in order]
def joint(g,h,uu,vv):
 U=uu;V=vv;su=sum(1<<j for j in U);sv=sum(1<<j for j in V)
 # independent leftover incursions at every pair of shared positions only (no ambiguity).
 for i in range(15):
  for j in range(i):
   z=U[i];b=U[j];v=V[i];w=V[j]
   if (g[z]&g[b]).bit_count()+((h[v]&h[w])&~sv).bit_count()>2-(g[z]>>b&1):return False
 return True
def get():
 br=read();graphs=[graph(*b) for b in br];flat=[];inverse=collections.defaultdict(list)
 for i,g in enumerate(graphs):
  for j,e in enumerate(E):
   k,o=oriented(g,e,False);flat.append((i,j,k,o));l,oo=oriented(g,e,True);inverse[l].append((i,j,oo))
 edges=set(); maps=[]
 for i,e,k,os in flat:
  for j,f,ot in inverse[k]:
   oa=os[0] # fix one orientation of the first interface; second list covers every isomorphism 
   for ob in ot:
    if joint(graphs[i],graphs[j],oa,ob):edges.add((i,e,j,f));maps.append((i,e,j,f,oa,ob))
 print('atlas',len(br),'multigraph',len(edges),'maps',len(maps),flush=True)
 live=set(range(len(br)))
 while 1:
  new={i for i in live if all(any(a==i and b==e and j in live for a,b,j,k in edges)for e in range(3))}
  print('3 support',len(new),flush=True)
  if new==live:break
  live=new
 return br,graphs,edges,maps,live
if __name__=='__main__':
 br,gr,edges,mp,live=get()
 assert (len(gr),len(edges),len(mp),len(live))==(332,32110,275640,142)
 with open('g27.dat','w')as o:
  for g in gr:print(*g,file=o)
 with open('joinraw-edges.txt','w')as o:
  for e in sorted(edges):print(*e,file=o)
 with open('live142.dat','w')as o:print(*sorted(live),file=o)
 with open('outside15.dat','w')as o:
  for i,e,j,h,u,v in mp:
   if i in live and j in live:print(i,e,j,h,*u,*v,file=o)
 assert sum(a in live and b in live for a,e,b,f,_,_ in mp)==97848
