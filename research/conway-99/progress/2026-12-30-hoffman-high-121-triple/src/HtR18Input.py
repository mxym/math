from HtSatUpdate import *
from HtTip import matchings
from itertools import combinations
can={tuple(map(int,w.split()[2:4]))for w in open('HtCanon18.txt')}
for s in open('HtMixOut.txt'):
 d=read(s);ix=d[0];p='Ht18board%d.json'%ix
 if not os.path.isfile(p):continue
 for j,t in enumerate(json.load(open(p))):
  if (ix,j)not in can:continue
  I,V,z=loaded(d,t,j)
  if isinstance(z[0],str):continue
  ix,n,L,H,fs,it=z;diff=fs[0]-fs[1];pos=diff>0;h=L@pos.astype(np.int8);root=int(np.flatnonzero((diff==0)&(h==3))[0]);R=np.flatnonzero(L[root]);M=matchings(z,root)[0];print(ix,j,root,len(M),file=sys.stderr,flush=True)
  for mi,m in enumerate(M):
   W=[ix*100+j,n,root,mi,len(it),len(I),*map(int,I)]
   for f,(c,k)in zip(fs,it):W.extend([c,k,hexs(f==1),hexs(f==-1)])
   for v in range(99):W.extend([hexs(L[v]),hexs(H[v])])
   for u,v in m:W.extend([int(u),int(v)])
   print(*W)
