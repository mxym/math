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


# signed isometry sum: R is a generator of the order-eight circle; each nonzero norm has eight points.
chi={}
for r in range(1,7):
 vs=[(i,j)for i,j in product(range(7),repeat=2)if(i*i+j*j)%7==r];u=vs[0]
 assert len(vs)==8
 for j in range(8):
  assert u not in chi;chi[u]=(-1)**j
  u=((2*u[0]-2*u[1])%7,(2*u[0]+2*u[1])%7)
 assert u==vs[0]
assert [chi[c]for c in [(0,2),(2,0),(3,3),(3,4)]]==[1,1,-1,-1]
ats=[z for z in ats if den(*z)==8];N=len(ats);bs={};eqs=[]
def row(de,sh,n,h,which=2):
 sc=1 if sh is None else 3;v2=9*dot(h,times(GRAM,h));t=tab[sh,n];v=[]
 for a,sq in ats:
  z=0
  for w in t.get((a,sq),[]):
   c=tuple((w[i]+5*w[i+1])*pow(sc,-1,7)%7 for i in(0,2));ip=3//sc*dot(w,h)
   z+=chi[c]*(der2(de,ip,v2,2*n) if which==2 else harmonic(de,ip,v2,2*n))
  v.append((1+int(a!=0))*z)
 return v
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
chk({(0,26):1})
# Repeat the character average at physical degree zero to check the actual traces independently.
bs.clear();eqs.clear()
for de in (2,4,6,8,10,14):
 for sh,h in product(sd,[(1,0,0,0),(1,2,3,1),(1,-1,1,-2),(1,3,2,-1),(1,2,4,8),(2,3,5,7)]):
  r,s,t=[row(de,sh,n,h,0) for n in (1,2,3)]
  if de==2:eq([jj+48*ii for ii,jj in zip(r,s)]);eq([kk+195804*ii for ii,kk in zip(r,t)])
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[de];eq([kk-u*ii-v*jj for ii,jj,kk in zip(r,s,t)])
M=sm.Matrix([r[:-1]for r in eqs]);piv=list(sorted(bs));f=[j for j in range(N)if j not in piv];B=M[:,piv].inv()*M[:,f]
chk({(0,26):1})
print("PASS four actual 026 projected covariance tensors agree across the axis/diagonal partition, including exact zero trace.")
