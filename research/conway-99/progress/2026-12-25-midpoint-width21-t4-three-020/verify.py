from itertools import combinations
n=(5,5,5,6,6,5,5,5)
ix=(0,3,5,6);blocks=[(n[i],n[7-i])for i in ix]
small=[i for i,z in enumerate(blocks)if z==(5,5)]
assert blocks==[(5,5),(6,6),(5,5),(5,5)]
s=[]
for i in small:
 v=[0]*42;a=sum(sum(z) for z in blocks[:i])
 for k in range(10):v[a+k]=1 if k<5 else -1
 s.append(tuple(v))
f=[tuple(a-b for a,b in zip(s[i],s[j]))for i,j in combinations(range(3),2)]
dot=lambda v,w:sum(a*b for a,b in zip(v,w))
assert [dot(v,v)for v in f]==[20]*3
assert [abs(dot(f[i],f[j]))for i,j in combinations(range(3),2)]==[10]*3
assert 4*5-4==16>15 and [4*5-t for t in [5,6,7]]==[15,14,13]
print('PASS three 5+5 actual blocks, three norm-20 legs, all |products|=10, density 16>15.')
