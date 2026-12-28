from itertools import product,combinations
from fractions import Fraction as F
def gram(x,y,M):
    return sum(v*w*M[i][j] for i,v in enumerate(x) for j,w in enumerate(y))
def E(i,n):return tuple(int(j==i) for j in range(n))
def sub(*terms):return tuple(map(sum,zip(*([a*t for a in v] for t,v in terms))))
assert [s for s in range(-20,21) if s%7==6 and 18+2*s>=14 and 40-2*s>14]==[-1,6]
assert [s for s in range(-20,21) if s%7==0 and 18+2*s>=14 and 40-2*s>=14]==[0,7]
for count in (2,3):
 n=1+count+2
 f,*ms=[E(i,n) for i in range(n)]
 h=sub((count,f),*[(-1,u) for u in ms])
 idx=[(i,j) for i,j in combinations(range(count+2),2) if (i<count)==(j<count)]
 for ss in product([-1,6],repeat=len(idx)):
  M=[[0]*n for i in range(n)];M[0][0]=18
  for i in range(1,n):M[i][0]=M[0][i]=10;M[i][i]=20
  for (i,j),s in zip(idx,ss):M[i+1][j+1]=M[j+1][i+1]=s
  gg=lambda u,v:gram(u,v,M)
  assert gg(f,h)==(-4 if count==2 else 4)
  if count==3:assert gg(h,h)<=10;continue
  assert gg(h,h)==16-14*ss.count(-1)
  if gg(h,h)!=16:continue
  a=sub((1,ms[0]),(-1,ms[1]));b=sub((1,ms[2]),(-1,ms[3]))
  assert [[gg(x,y)for y in (h,a,b)]for x in (h,a,b)]==[[16,0,0],[0,28,0],[0,0,28]]
  corners=[sub((1,f),(-1,u),(-1,v)) for u in ms[:2]for v in ms[2:]]
  assert set(corners)=={sub((F(1,2),h),(F(i,2),a),(F(j,2),b))for i,j in product([-1,1],repeat=2)}
  assert {abs(gg(x,y))for x,y in combinations(corners,2)}=={4,10}
  for i,u in enumerate(ms[:2]):
   for j,v in enumerate(ms[2:]):
    g=corners[i*2+j];blue=(f,sub((1,f),(-1,u)),sub((1,f),(-1,v)),g)
    assert {abs(gg(x,y))for x,y in combinations(blue,2)}=={2,8}
    assert {abs(gg(g,x))for x in corners}=={4,10,18}
    assert abs(gg(u,a))==abs(gg(v,b))==14 and gg(u,b)==gg(v,a)==0
    assert sub((1,u),(-gg(u,a)//14,a))==ms[1-i]
    assert sub((1,v),(-gg(v,b)//14,b))==ms[3-j]
assert [v for v in range(-30,31) if max(abs(v+42),abs(v-42))<=40]==[]
assert 18+2*7==32
print("PASS: same-sign residues; native-014 exclusion; all four 2x2 and all sixteen 3x2 Grams; physical boxes, corner flags and inverse signs; odd-seven split multiplicity.")
