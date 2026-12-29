from HtUpdate import *
from HtTip import matchings
can={tuple(map(int,w.split()[4:8]))for w in open('HtCanonRoot.txt')};seq=0
for line in open('HtRoot.out'):
 s,inf=line.split(' Info ');d=read(s);ix,n,L,H,fs,it=d;fr,mi,j=map(int,inf.split());tag=ix,fr,mi,j
 if tag not in can or fr!=0:continue
 seq+=1
 f=1;I=np.unique(np.r_[np.arange(n),np.flatnonzero(L[f]),np.flatnonzero(fs[f]!=0)]);plist=matchings(d,f)[0];print(seq,*tag,len(plist),file=sys.stderr,flush=True)
 for md,m in enumerate(plist):
  W=[seq,n,f,md,len(it),len(I),*map(int,I)]
  for u,(q,k)in zip(fs,it):W.extend([q,k,hexs(u==1),hexs(u==-1)])
  for a,b in zip(L,H):W.extend([hexs(a),hexs(b)])
  for u,v in m:W.extend([int(u),int(v)])
  print(*W)
