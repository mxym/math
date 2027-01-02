"""Standard-library, integer-only check of station prices."""
from pathlib import Path
import base64,gzip,json,sys
p=Path(__file__).resolve().parent;sys.path.insert(0,str(p))
from boards import *
from fractions import Fraction
from math import ceil
def dot(a,b):
 assert len(a)==len(b);return sum(x*y for x,y in zip(a,b)if x and y)
def certify(N,pk,c,W,fix=(),ch=None):
 masks=[(u,j)for u,ls in c for j in ls];o=[enc(u,v,i)for i,x in enumerate(pk)for u,v in x]
 O=[bit(q[n:n+3]) for q in o for n in (0,3)]
 F=[[int(u>>v&1)-int(w>>v&1)for v in range(18)]for u,w in zip(O[::2],O[1::2])]
 G=[(i,j)for i in range(8)for j in ix if i//2!=j]
 H=[(2*i+a,2*j+b)for i,j in C(range(8),2)for a,b in product(range(2),repeat=2)]
 K=list(C(range(18),2));G0=list(zip(C(ix,2),fix))
 Extra=[(2*i+1-sg,a,b)for i,Z in enumerate(o)for sg in range(2)for a,b in C(Z[3*sg:3*sg+3],2)] if fix else []
 def extdot(i,j):return dot(F[i],F[j])
 T0=([81]+[10]*18+[2-((N[i]>>j)&1)-pc(N[i]&N[j])for i,j in K]+[5]*16+
   [-4*F[i][j]-sum(F[i][h]for h in bits(N[j]))for i in range(8)for j in range(18)]+
   [2-extdot(i,2*j)-extdot(i,2*j+1)for i,j in G]+
   [val-extdot(2*i,2*j)for (i,j),val in G0])
 U0=[1-pc(O[x]&O[y])for x,y in H]+[pc(N[a]&N[b]&O[x])-1 for x,a,b in Extra]+[1]
 if ch is not None:
  P=[([configs(N,a)[ch[i]]]if i<len(ch) else configs(N,a))for i,a in enumerate(o)]
  X=[sorted(set(y for l in ls for y in l))for ls in P]
  assert max(i for i in ch)<4
  pos=len(T0)
  for i,ls in enumerate(P):
   eta=W[pos];pos+=1;lamb=W[pos:pos+len(X[i])];pos+=len(lamb)
   for profile in ls:assert eta-sum(c*profile.count(y)for c,y in zip(lamb,X[i]))<=0
  E0=sum(([1]+[0]*len(q)for q in X),[])
 else:E0=[]
 ne=len(T0)+len(E0);rhs=T0+E0+U0
 assert len(W)==len(rhs) and all(isinstance(t,int)for t in W)and max(W[ne:])<=0
 gap=dot(rhs,W);assert gap>0
 for m,zz in masks:
  A=[m>>i&1 for i in range(18)];B=[zz>>i&1 for i in range(16)];v=[a-b for a,b in zip(B[::2],B[1::2])]
  col=([1]+A+[A[i]*A[j]for i,j in K]+B+[v[i]*a for i in range(8)for a in A]+
       [v[i]*(v[2*j]+v[2*j+1])for i,j in G]+[v[2*i]*v[2*j]for (i,j),val in G0])
  if ch is not None:
   for i,ls in enumerate(X):
    sig=bit(j for j,x in enumerate(o[i])if A[x]);col += [0]+[B[2*i+sg]*int(sig==b)for sg,b in ls]
  col += [B[x]*B[y]for x,y in H]+[-B[x]*A[a]*A[b]for x,a,b in Extra]+[int(pc(m)==6)]
  assert dot(col,W)<=0
 return len(masks),gap
def main():
 W=json.loads(gzip.decompress(base64.b85decode(''.join(f.read_text().strip()for f in sorted(p.glob('rows-*.txt'))))))
 allstats=[];seen=set();child=0
 for k,t in enumerate(boards()):
  N=rows(t);C0,mask=outreach(N)
  L=packs(t);assert len(L)==[26,39,56,16,20][k]
  for j,pk in enumerate(L):
   c=build(N,pk,mask);key=f'{k}/{j}'
   if key in W:
    allstats.append(certify(N,pk,c,W[key]));seen.add(key);continue
   assert(k,j)==(2,51)
   todo=[()]
   while todo:
    x=todo.pop();key='g'+''.join(map(str,x))
    if key in W:
     allstats.append(certify(N,pk,c,W[key],fix=x));seen.add(key);child+=1
    elif len(x)<6:todo.extend(x+(v,)for v in (0,2))
    else:
     assert x==(2,0,2,2,0,2)
     M=[[16*int(i==j)for j in range(8)]for i in range(8)]
     for (a,b),v in zip(C(ix,2),x):
      for i,j in product(range(2), repeat=2):M[2*a+i][2*b+j]=M[2*b+j][2*a+i]=v if i==j else 2-v
     r=0
     for j in range(8):
      a=next((i for i in range(r,8)if M[i][j]%7),None)
      if a is None:continue
      M[a],M[r]=M[r],M[a];v=[t*pow(M[r][j],-1,7)%7 for t in M[r]]
      for h in range(r+1,8):M[h]=[(u-M[h][j]*b)%7 for u,b in zip(M[h],v)]
      r+=1
     assert r==5
  print('board',k,'templates',len(L),flush=True)
 assert len(boards())==5 and len(seen)==len(W)
 print('PASS rank40 without 125: four exceptional receipts cannot share an oriented 018:',len(allstats),child,sum(n for n,g in allstats),min(g for n,g in allstats))
if __name__=='__main__':main()

# Exact specialization of the three unrestricted 139-column prices in the previous theorem.
if __name__=='__main__':
 A=Fraction(3798628616358879441646895545220329268783,7700271853845139965640637733422042167900)
 R=[(Fraction(215722,239),Fraction(11529,239),0,Fraction(735,239)),(Fraction(96428,77),Fraction(2823,55),A,Fraction(1467,385)),(Fraction(56362,47),Fraction(2281,47),Fraction(4,47),Fraction(115,47))]
 L=[180,194,232,266]
 zz=[[b+c*(66-2*D)+ell-44*D for D,ell in zip(range(30,34),L)]for b,c,a,w in R]
 assert zz[0][0]==Fraction(12436,239) and R[0][3]>3 and R[1][3]>3
 assert [ceil(x/A)for x in zz[1]]==[852,584,363,135]
 assert [2*ceil(x/(2*(3-R[2][3])))for x in zz[2]]==[634,404,218,24]
 print('PASS rank40 double-absence D>=31; N230=0 implies D>=34; N337=0 with D=31,32,33 requires oriented N018>=404,218,24')
