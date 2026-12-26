"""All exact arithmetic; takes the seed file and the output of boards.cpp."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import sys
S=((1<<28)-1)^15
def bits(s):
 while s:
  b=s&-s;yield b.bit_length()-1;s^=b
def cuts(A):
 for u in bits(S):
  def c6(p,used):
   if len(p)==6:
    if not (A[u]>>p[-1]&1)or p[1]>p[-1]:return
    if any((A[i]&used).bit_count()!=2 for i in p):return
    ring=0
    for i in p:ring|=A[i]&S&~used
    z=S&~(used|ring)
    if z.bit_count()!=6 or z<used or any((A[i]&z).bit_count()!=2 for i in bits(z)):return
    if any((A[i]&z).bit_count()!=1 or (A[i]&used).bit_count()!=1 for i in bits(ring)):return
    cycles=[];remain=ring
    while remain:
     a=next(bits(remain));prev=-1;v=a;L=[]
     while v not in L:
      L.append(v);ss=list(bits(A[v]&ring));assert len(ss)==2;vnext=next(x for x in ss if x!=prev);prev,v=v,vnext
     if v!=a or len(L)%4:return
     cycles.append(L);remain^=sum(1<<s for s in L)
    for sh in product(range(4),repeat=len(cycles)):
     c=sum(1<<s for L,ph in zip(cycles,sh)for i,s in enumerate(L)if (i+ph)%4<2)
     if c<ring^c:yield used,z,c,ring^c
    return
   for v in bits(A[p[-1]]&S&~used&~((1<<(u+1))-1)):yield from c6(p+[v],used|1<<v)
  yield from c6([u],1<<u)
def good(A):
 return all((A[i]&A[j]).bit_count()+((A[i]>>j)&1)<=2 for i,j in combinations(range(len(A)),2))
def border(A,col):
 n=len(A);B=A[:]+[col]
 for i in bits(col):B[i]|=1<<n
 return B
def psd(B):
 n=len(B);prev=1
 for i in range(n):
  piv=B[i][i]
  if piv<0:return False
  if not piv:
   if any(B[i][i+1:]):return False
   continue
  for j in range(i+1,n):
   for k in range(j,n):
    z,r=divmod(piv*B[j][k]-B[i][j]*B[i][k],prev);assert not r;B[j][k]=B[k][j]=z
  prev=piv
 return True
def test(A,f,h,g):
 n=len(A);a=sum(x*y for x,y in zip(f,g));assert sum(x*y for x,y in zip(h,g))==a
 den=5760-24*a*a;assert den>0
 M=[[384-a*a,a*a-96,-12*a],[a*a-96,384-a*a,-12*a],[-12*a,-12*a,240]]
 rs=list(zip(f,h,g));H=[[sum(x*y for x,y in zip(col,row))for col in M]for row in rs]
 B=[[den*(27*(i==j)-9*((A[i]>>j)&1)+1)-63*sum(x*y for x,y in zip(H[i],rs[j]))for j in range(n)]for i in range(n)]
 return psd(B)
def nooutside(A,f,h,i):
 n=len(A);j=i+1
 if (A[i]&A[j]).bit_count()+((A[i]>>j)&1)>=2:return False
 tpair=3<<i;bad=[sum(1<<y for y in range(n)if x!=y and (A[x]&A[y]).bit_count()+((A[x]>>y)&1)>=2)for x in range(n)]
 groups=[[[]for t in range(16)]for k in range(2)]
 for k,F in enumerate((f,h)):
  for old in range(65536):
   if old&tpair!=tpair or old.bit_count()>6:continue
   t=old&15;x=t|((old&~15)<<(12*k));v=list(bits(x))
   if sum(F[s]for s in v) or any(bad[s]&x for s in v):continue
   ban=0
   for s in v:ban|=bad[s]
   groups[k][t].append((x,ban))
 for t in range(16):
  for x,b in groups[0][t]:
   for y,_ in groups[1][t]:
    z=x|y
    if not b&y and all((z&r).bit_count()+((z>>k)&1)<=2 for k,r in enumerate(A)):return False
 return True
def run(boards,glues):
 ct=Counter()
 for l in glues:
  sid,_,*A=map(int,l.split());T=boards[sid];assert len(A)==28
  f=[1,1,-1,-1]+[1 if j<8 else -1 for j in range(16)if j not in T[:4]]+[0]*12
  h=[1,1,-1,-1]+[0]*12+[1 if j<8 else -1 for j in range(16)if j not in T[4:]]
  v=[x-y for x,y in zip(f,h)];ct['old']+=1
  for z,w,c,e in cuts(A):
   ct['decomp']+=1;g=[v[i]*((z>>i&1)-(w>>i&1))for i in range(28)]
   if sum(v[i]for i in bits(c))or sum(v[i]for i in bits(e)):continue
   # Root pair either both shared or both exterior. All unspecified T-root incidences absent.
   opts=[(i,j)for i,j in product(range(4),repeat=2)if i!=j and (A[i]>>j)&1 and A[i]&S==c and A[j]&S==e]
   if sum(f[i]for i in bits(c))==sum(f[i]for i in bits(e))==0:opts.append((28,29))
   for p,q in opts:
    if p==28:
     B=border(border(A,c),e|1<<28);f1=f+[0,0];f2=h+[0,0];G=g+[0,0]
     if not good(B):continue
    else:B=A;f1=f;f2=h;G=g
    ct['root',p==28]+=1
    if not test(B,f1,f2,G):continue
    ct['rootpsd',p==28]+=1;assert p==28
    for m in range(16):
     if (m&3).bit_count()!=(m>>2).bit_count():continue
     C=border(B,m|1<<p|1<<q)
     if not good(C):continue
     ct['capcommon']+=1
     if not test(C,f1+[0],f2+[0],G+[0]):continue
     ct['cappsd']+=1
     if not any(nooutside(C,f,h,i) for i in (0,2)):raise AssertionError((sid,p,q,m))
 print('Counts:',ct)
 assert ct==Counter({'old':416,'decomp':3048,('root',True):416,('root',False):4,('rootpsd',True):16,'capcommon':40,'cappsd':16})
 print('PASS: 416 glued double-hexagon supports, 420 actual-edge candidates, 16 after joint PSD, 16 capped survivors all missing a necessary common-neighbor column.')
if __name__=='__main__':
 b=[tuple(map(int,l.split()))for l in Path(sys.argv[1]).read_text().splitlines()];assert len(b)==5412
 run(b,Path(sys.argv[2]).read_text().splitlines())
