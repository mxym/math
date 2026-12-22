#!/usr/bin/env python3
"""Two exact Lee-budget tests on four projective lines. Python standard library."""
from itertools import combinations,product

def directions(d):
    out=[]
    for a,b in [(1,i) for i in range(7)]+[(0,1)]:
        q=(a*a*d[0]+b*b*d[1])%7
        if not q: continue
        norm=1 if q in (1,2,4) else 5
        s=next(z for z in (1,2,3) if z*z*q%7==norm)
        out.append((a*s%7,b*s%7,norm))
    return out

def kernel(P):
    # Binary third symmetric tensor in a fixed common basis. Free coordinates size 1 or 2.
    M=[[x**(3-i)*y**i%7 for x,y,n in P] for i in range(4)]
    piv=[]
    for j in range(len(P)):
        i=len(piv)
        if i==4:break
        r=next((r for r in range(i,4) if M[r][j]),None)
        if r is None:continue
        M[i],M[r]=M[r],M[i]
        M[i]=[(a*pow(M[i][j],-1,7))%7 for a in M[i]]
        for h in range(4):
            if h!=i:
                c=M[h][j]
                M[h]=[(a-c*b)%7 for a,b in zip(M[h],M[i])]
        piv.append(j)
    assert len(piv)==4
    free=[j for j in range(len(P)) if j not in piv]
    for f in product(range(7),repeat=len(free)):
        co=[0]*len(P)
        for j,k in zip(free,f):co[j]=k
        for i,j in enumerate(piv):co[j]=-sum(M[i][k]*v for k,v in zip(free,f))%7
        if all(co):
            assert all(sum(w*x**(3-i)*y**i for w,(x,y,n) in zip(co,P))%7==0 for i in range(4))
            yield co


opt={}
for a,b in product(range(-9,10),range(-48,49)):
 if 5*abs(a)+abs(b)>20 or (a+3*b)%7:continue
 k=(a+3*b)//7
 if k%7:opt.setdefault(k%7,[]).append((a,b,k,0))
out={}
def calc(key,d,mb):
 o=0;mat=[]
 for (A,x),(B,y)in combinations(mb,2):
  ok=(((1 if A*B>0 else -1)*(x[0]*y[0]*d[0]+x[1]*y[1]*d[1]))%7==6)
  if ok:o+=abs(A*B);mat.append((A,B))
 M=max(sum(abs(A)for A,x in mb if (w[0]*x[0]+w[1]*x[1])%7 in (1,6))for w in product(range(7),repeat=2))
 out.setdefault(key,set()).add((o,M))
for d in [(1,1),(1,3),(1,0),(3,0)]:
 ds=directions(d)
 for n in (5,6):
  for P in combinations(ds,n):
   for co in kernel(P):
    opts=[(opt.get(k,[])if m==5 else[(0,0,0,l)for l in(-2,-1,1,2) if(k+l)%7==0])for ((x,y,m),k)in zip(P,co)]
    for vals in product(*opts):
     cost=sum(5*abs(a)+abs(b)+7*abs(l)for a,b,k,l in vals)
     if cost>48 or any(sum((k+b)*p[i]for (_,b,k,l),p in zip(vals,P))%7 for i in(0,1)):continue
     key=(sum(abs(a)for a,b,k,l in vals),sum(abs(b)for a,b,k,l in vals),sum(7*abs(l)for a,b,k,l in vals))
     calc(key,d,[(b,p[:2])for (_,b,_,_),p in zip(vals,P)if b])
 # Three normalized b directions sum zero; each physical mark corresponds to sign b times p.
 for P in combinations([z for z in ds if z[2]==5],3):
  for vv in product((-1,1),repeat=3):
   if not any(sum(b*p[i]for b,p in zip(vv,P))%7 for i in(0,1)):
    calc((9,3,0),d,[(b,p[:2])for b,p in zip(vv,P)])
expected={(1,16,14):{(0,14)},(2,10,28):{(0,10),(25,10)},(3,15,14):{(0,10)},(4,28,0):{(0,28)},(9,3,0):{(0,2)}}
assert out==expected
for k in sorted(out):print(k,sorted(out[k]))
# Recheck the field discriminants and the signed-pair numerical ceilings.
det=lambda m:pow(-2,m-1,7)*(-2+3*m)%7
assert (det(2),det(4),det(6))==(6,4,6)
def B(m):
 q,r=divmod(m,5)
 return m*(m-1)-r*(q+1)*q//2-(5-r)*q*(q-1)//2
assert [B(m)for m in range(3,11)]==[6,12,20,29,40,53,68,85]
assert [B(i)+10*i for i in range(3)]==[0,10,22]
print('PASS: three Gram determinants, paired cut table, odd-shell counts 0,10,22.')

