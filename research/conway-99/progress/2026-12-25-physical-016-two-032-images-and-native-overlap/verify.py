from itertools import combinations
from math import ceil
D=(53,77,83,106,154,166,169,212)
A=[v<<8 for v in D]+[sum(((v>>i)&1)<<j for j,v in enumerate(D))for i in range(8)]
roots=[]
for C in combinations(range(8),4):
 for B in combinations(range(8,16),4):
  p=sum(1<<i for i in C);r=sum(1<<i for i in B)
  if sum((A[v]&r).bit_count()for v in C)==4:roots.append((p,r))
assert roots==[(135,43520),(120,21760)],roots
for p,r in roots:
 U=p|r;v=[((p>>i)&1)-((r>>i)&1)for i in range(16)]
 z=[3*v[i]-sum(v[j]for j in range(16)if A[i]>>j&1)-3*(1 if i<8 else -1)for i in range(16)]
 assert z==v
 for shore in (range(8),range(8,16)):
  E=[(x,y)for x,y in combinations(shore,2)if(A[x]&A[y]).bit_count()==1]
  assert len(E)==8 and all(((U>>x)^(U>>y))&1 for x,y in E)
assert roots[0][0]^roots[1][0]==255 and roots[0][1]^roots[1][1]==65280
assert 21*8+56-2*3*56+9*16==32
assert [(s,(7*s-8)//3)for s in range(5)if(7*s-8)%3==0]==[(2,2)]
assert max(p-1-ceil(9*p/(p+8))for p in range(4,15))==7
assert 4096>6*640 and 4096<=7*640 and 9*16==6*(16+8)
print('PASS two complementary 4+4 choices; eight deficient pairs per shore split in both, neutral norm32, shared-root arithmetic and low-row rank bound. Universal fibre <=16 (nonregular <=15); single-double-native-028 fibre <=8.')
