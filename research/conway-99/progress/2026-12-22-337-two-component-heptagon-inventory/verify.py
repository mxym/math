import runpy,sys
base=runpy.run_path(sys.argv[1]);globals().update({k:v for k,v in base.items() if not k.startswith('__')})

def hepts(N):
 n=len(N);out=set()
 for i in range(n):
  def rec(path,used):
   v=path[-1]
   if len(path)==7:
    if (N[v]>>i&1) and all((N[j]&used).bit_count()==2 for j in path):out.add(used)
    return
   V=N[v]&~used&~((1<<(i+1))-1)
   while V:
    b=V&-V;V-=b;rec(path+[b.bit_length()-1],used|b)
  rec([i],1<<i)
 return out

from functools import lru_cache
import hashlib,json
@lru_cache(None)
def hc(V):
 N,p,q=V
 cy=hepts(N)
 flags=[((h&p).bit_count(),(h&q).bit_count()) for h in cy]
 return (len(flags),sum(a>0 and b>0 for a,b in flags),sum(1<=a<=3 and 1<=b<=3 for a,b in flags))
def run_case(n,e,h,x):
 K,T,P=joint(n,e,h,x);stats=[[],[]]; hh=Counter();raw=[]
 for ii,((i,f),(j,g)) in enumerate(P):
  G=gram_pairs(K[i],T[j],f,g);pos=stable_psd(G)
  L,R=hc(K[i]),hc(T[j]);row=[i,f,j,g,int(pos),*L,*R];raw.append(row)
  stats[0].append((L,R))
  if pos:stats[1].append((L,R));hh[(L[0],L[1],R[0],R[1])]+=1
 for stage,st in enumerate(stats):
  print('census',n,e,h,x,stage,len(st),'L/R/sum',[tuple(min(v) for v in zip(*[(a[k],b[k],a[k]+b[k]) for a,b in st])) for k in range(3)],flush=True)
 print('freq',sorted(hh.items()),'digest',hashlib.sha256(json.dumps(sorted(raw),separators=(',',':')).encode()).hexdigest(),flush=True)
 assert min(a[1]+b[1] for a,b in stats[1])>=18
if __name__=='__main__':
 for p in ((17,5,0,5),(16,4,1,4),(16,4,0,4)):run_case(*p)
