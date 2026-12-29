from HtUpdate import *
for l in open('HtTwo.out'):
 s,info=l.split(' Info ');d=read(s);ix,n,L,H,fs,it=d;fr,mi,j=map(int,info.split());I=np.unique(np.r_[np.arange(n),np.flatnonzero(np.any(fs[:2]!=0,axis=0)),np.flatnonzero(L[0]|L[1])]);W=[ix*10**5+mi*1000+j,n,len(I),*map(int,I),len(it)]
 for u,(q,k)in zip(fs,it):W.extend([q,k,hexs(u==1),hexs(u==-1)])
 for a,b in zip(L,H):W.extend([hexs(a),hexs(b)])
 print(*W)
