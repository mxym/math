import HtCanon as h
from HtMixMom import *
for line in open('HtR18.out'):
 s,inf=line.split(' Info ');d=read(s);ix,n,L,H,fs,it=d;rt,mi,j=map(int,inf.split());I=np.unique(np.r_[np.arange(n),np.flatnonzero(L[rt]),np.flatnonzero(np.any(fs[:2]!=0,axis=0))]);V=L[I[:,None],I];tag=ix,rt,mi,j;h.tag=tag;u,sw=h.equivalence(d,I,V,rt);print(*tag,*u,sw,flush=True)
