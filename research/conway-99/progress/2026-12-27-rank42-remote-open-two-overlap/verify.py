from pathlib import Path
import sys,json
from scipy.sparse import csr_matrix,vstack
import numpy as np
def base():
 s=(Path(sys.argv[3])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0]
 a,z=s.index('def anti('),s.index('def restab(');r=s[a:z]
 assert r.count('return E,br,L,bl')==1
 # Expose the previously computed column labels and both spectrum-selector widths. No constraint changes.
 r=r.replace('return E,br,L,bl','return E,br,L,bl,(rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq),nx,ny')
 g={'__name__':'twooverlap'};exec(s[:a]+r+s[z:],g);return g
def superopen(V,yy):
 E,b,L,d,info,nx,ny=V
 rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq=info;p=(rr==0).astype(int);W=1-Y
 m=yh-1;base=W*(1+(c+f-2*i>0)); clash=W*((f==1)&(i==1)&(c==2))
 sx=Y*(1-p)*(h-2+c);z0=Z-C
 extra=[]
 for A,Ct,cl in [(c,C,clash),(i,I,clash),(c-i,C-I,0)]:
  row=base+sx*A-Ct*m*(m-1)-cl
  extra.append(np.r_[row,np.zeros(nx,int),-np.array([z[3]for z in yy])])
 L=vstack([L,csr_matrix(np.asarray(extra,np.int32))],format='csr');d=np.r_[d,np.zeros(len(extra),int)];return E,b,L,d

def verify(x,y,g,pr):
 seven={(143,14),(144,14),(144,15),(145,15),(145,16),(146,16),(146,17)}
 assert len(x)==468 and len(y)==1544
 yy=[w for w in y if tuple(w[:2])in seven];assert {tuple(w[:2])for w in yy}==seven
 xx=[w for w in x if w[1]<=max(v[1]for v in yy)-6 and w[0]<=max(v[0]for v in yy)-18]
 V=g['anti'](4,0,2,0,max(v[1]for v in yy),0,yy,xx,2);E,b,L,d=superopen(V,yy)
 E=vstack([csr_matrix(np.ones((1,E.shape[1]),np.int32)),E],format='csr');b=np.r_[101,b]
 cols,rhs=g['check']((E,b,L,d),pr);print('PASS all seven neutral two-overlap spectra in one root:',len(xx),len(yy),cols,rhs)
from functools import cache
from itertools import combinations
@cache
def invol(t):
 if not t:return ((),)
 a,*rest=t;r=tuple(rest);out=[((a,a),)+z for z in invol(r)]
 for i,b in enumerate(r):
  sub=r[:i]+r[i+1:];out.extend(((a,b),(b,a))+z for z in invol(sub))
 return tuple(out)
def rook():
 V=set(range(9));A={x:{y for y in V-{x}if x//3==y//3 or x%3==y%3}for x in V};p=0;n=tests=sharp=strength=0
 for bits in range(1,512,2):
  X={i for i in V if bits>>i&1};O=V-X;C=O&A[p];R=X-A[p]-{p}
  for iv in invol(tuple(sorted(O))):
   f=dict(iv)
   if any((b in A[a])!=(f[b]in A[f[a]])for a,b in combinations(O,2)):continue
   F={f[a]for a in C};I=C&F;Z=C|F;Y=X|Z;W=V-Y;n+=1
   if W and C!=F:strength+=1
   pairs={(a,b)for a,b in combinations(sorted(Y),2)if b not in A[a]and len(A[a]&A[b]&Y)==1}
   base=len(W)+sum(bool(A[z]&(C^F))for z in W)
   for k in range(len(C)+1):
    for L in map(set,combinations(sorted(C),k)):
     extra=dup=0
     for j in L:
      S=(A[j]&Y)-{p};m=len(S);raw=sum(len(A[x]&R)for x in S)-m*(m-1)
      exact=sum(tuple(sorted((j,y)))in pairs for y in R)
      assert raw<=exact
      extra+=raw;dup+=raw*(1+int(j not in I))
     clash=sum(len(A[z]&F)==1 and bool(A[z]&I&L)and A[z]&F!=A[z]&C for z in W)
     assert base+extra-clash<=len(pairs)and base+dup-clash<=len(pairs)
     if dup>clash and W and C!=F:sharp+=1
     tests+=1
 print('rook graph exact reference:',n,'induced ordinary involutions;',tests,'subsets;',strength,'nontrivial proper configurations;',sharp,'strict improvements')
 return n,tests,strength,sharp

if __name__=='__main__':
 assert rook()==(635,3511,160,48)
 g=base();x,y=g['restab'](0,2);verify(x,y,g,json.loads((Path(__file__).parent/'prices.json').read_text())['seven'])
