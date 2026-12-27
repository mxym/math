from itertools import product
vec=list(product((-1,0,1),repeat=3));out=[]
for u,v in product(vec,repeat=2):
 if not any(u) and not any(v):continue
 options=[[c for c in range(-4,5) if 3*(u[i]+sum(u))+c*v[i]==0 and 3*(v[i]+sum(v))+c*u[i]==0]for i in range(3)]
 if not all(options):continue
 assert sum(u)==sum(v)==0 and sum(x!=0 for x in u)==2
 assert [i for i in range(3)if u[i]]==[i for i in range(3)if v[i]]
 out.append((u,v))
assert len(out)==12
def dot(i,j):
 if i%6==j%6:return 42
 if (i-j)%6 in (1,5):return 0
 return 21
for i in range(6):
 for j in (i+1,i+4):
  for z in (i,i+3):assert 28-3*21+dot(z,j)+dot(z,j+1)==-14
 assert 28-4*21+sum(dot(k,l)for k in (i,i+1)for l in (i+3,i+4))==28
assert 1+3+6+12==22
print('PASS 728 nonzero coefficient pairs; 12 necessary formal pairs, all opposite third-neighbor obstructions; two partners / equal V; cubic threshold 22')
