import sys,subprocess,numpy as np
from mmeta import domain,INPUT,UU,fromhex,Z
def meta(g):
 t=iter(map(int,open('mmeta'+str(g)+'.in').read().split()));nn=next(t);zz=[tuple(next(t)for _ in range(4))for x in range(nn)];assert zz==Z
 while (k:=next(t))!=-1:
  i,n,m=[next(t)for _ in range(3)];w=[next(t)for _ in range(n)];forc=[next(t)for _ in range(m)];p=[next(t)for _ in range(30)];banks=[[[next(t)for _ in range(10)]for x in range(next(t))]for c in range(27)];yield k,i,w,forc,p,banks

_,H,*_=domain(4,0);A=fromhex(INPUT[UU[4]]);mat=np.array([[int(j in A[i])for j in range(24)]for i in range(24)],dtype=int);col=np.arange(24)//8;Q=2-mat-mat@mat-(col[:,None]==col[None,:]);np.fill_diagonal(Q,10);ids=[int(x)for x in sys.argv[1:]]
for f,ix,W,force,p,bank in meta(4):
 if ids and f not in ids:continue
 h=np.array([f//7**i%7 for i in range(4)])@H%7;ws=[[j for j in range(24)if w>>j&1]for w in W];tt={x:k for k,x in enumerate(Z)}
 out=[str(len(ws))]+[' '.join(map(str,row))for row in Q]+[' '.join(map(str,p))]+[' '.join(map(str,[tt[tuple(sorted(h[w]))],*w]))for w in ws]
 for bb in bank[:24]:out.append(str(len(bb)));out+=[' '.join(map(str,x))for x in bb]
 out+=[' '.join(map(str,row))for row in mat];open(f'global4-{f}.in','w').write('\n'.join(out)+'\n')
