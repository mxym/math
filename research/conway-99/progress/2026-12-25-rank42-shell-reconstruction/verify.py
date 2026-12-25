from pathlib import Path
exec((Path(__file__).resolve().parent/'arithmetic.py').read_text())
ats=[(a,t)for a,t in keys if basic(a,t)and(a,t)not in ((2,22),(0,0))]
@cache
def der2(d,s,v,n):
 return sum(z*(d-2*j)*(d-2*j-1)*s**(d-2*j-2)*(v*n)**j for j,z in enumerate(Z['harmonic_formula'](d))if d-2*j>=2)
N=len(ats);P=1000003;bs={};eqs=[]
def eq(vec,b=0):
 x=[F(v)for v in [*vec,b]];d=lcm(*(v.denominator for v in x));z=[int(d*v)for v in x];g=gcd(*z)
 if not g:return
 z=[v//g for v in z];v=np.asarray([j%P for j in z],np.int64)
 for i in sorted(bs):
  if v[i]:v=(v-v[i]*bs[i])%P
 if np.any(v):
  j=int(np.flatnonzero(v)[0]);bs[j]=v*pow(int(v[j]),-1,P)%P;eqs.append(z)

def row(de,sh,n,h):
 sc=3 if sh is None else 1;v2=9*dot(h,times(GRAM,h));bs=tab[sh,n]
 return [F((1+int(a!=0))*sum(der2(de,sc*dot(w,h),v2,2*n)for w in bs.get((a,t),[])),den(a,t))for a,t in ats]
for de in(2,4,6,8,10,14):
 for sh,h in product(sd,[(0,0,0,0),(1,0,0,0),(1,2,3,1),(1,-1,1,-2),(1,3,2,-1),(1,2,4,8),(2,3,5,7)]):
  r,s,t=[row(de,sh,n,h)for n in(1,2,3)]
  if de==2:eq([b+48*a for a,b in zip(r,s)]);eq([c+195804*a for a,c in zip(r,t)])
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de]
   eq([c-u*a-v*b for a,b,c in zip(r,s,t)])
 print(de,len(bs),N,flush=True)
M=sm.Matrix([r[:-1]for r in eqs]);piv=list(sorted(bs));f=[j for j in range(N)if j not in piv]
B=M[:,piv].inv()*M[:,f]
def chk(tar):
 w=sm.Matrix([[tar.get(at,0)for at in ats]]);assert w[:,piv]*B==w[:,f]
# Half-group real 026 + positive 446 covariance. Whole signed neutral shell uses both signs.
w={(0,26):1,(0,28):-2,(1,23):-4,(3,33):-4,(4,46):4};chk(w)
n={(0,26):4720,(0,28):2080,(1,23):100,(3,33):412,(4,46):832}
C=sum(k*n[a,t]*(F(t)-F(11,9)*a*a)for(a,t),k in w.items())/44
assert C==1120
# After S123=49P+s's'^T, divide by four and use S026=4Q, S028=2U028.
assert (C+4*49)/4==329
for a in (-1,0,1):
 for b in (-1,0,1):
  for e in (0,1):
   lhs=F(82768,7)*(-e+F(1,9))-144*(a+F(1,9))*(b+F(1,9))
   h=82-739*e-a-b-9*a*b
   assert lhs==16*h and (lhs<0)==bool(e) and (-9*h-(9*a+1)*(9*b+1))%739==0
   d=11824*(6+2*e)-144*(a-b)**2
   assert d%3==(2*e)%3 and (d//16)%9==6+2*e
 for i in (a,):
  h=3*739+82-2*i-9*i*i
  assert h=={-1:2292,0:2299,1:2288}[i]
assert all(739%d for d in range(2,28))
print("PASS exact 46-column second harmonics; raw 1120, positive lower frame 329; 18 site and edge types, rank-one modulus 739, ternary 4-shell recovery.")
