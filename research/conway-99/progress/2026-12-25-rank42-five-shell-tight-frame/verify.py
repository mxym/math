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
chk({(0,22):4,(0,26):1,(0,28):2,(3,33):8,(3,39):4})
chk({(0,22):-5,(0,26):-6,(0,28):8,(0,30):1,(0,32):1,(1,23):144})
chk({(0,22):32,(0,28):16,(0,30):2,(0,32):-1,(2,28):36,(2,30):18,(3,33):66})
stocks={(0,22):220,(0,26):4720,(0,28):2080,(0,30):35868,(0,32):89288,(1,23):100,(2,28):792,(2,30):1744,(3,33):412,(3,39):1026}
for v,c in [({(0,22):4,(0,26):1,(0,28):2,(3,33):8,(3,39):4},10136),({(0,22):-5,(0,26):-6,(0,28):8,(0,30):1,(0,32):1,(1,23):144},89824),({(0,22):32,(0,28):16,(0,30):2,(0,32):-1,(2,28):36,(2,30):18,(3,33):66},55160)]:
 assert sum(w*stocks[a,t]*(F(t)-F(11,9)*a*a)for(a,t),w in v.items())==44*c
assert 10136//7==1448 and (1448+7336)//9==976
print('PASS three exact real covariance identities, scalars 10136,89824,55160.',flush=True)
