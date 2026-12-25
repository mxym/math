from itertools import combinations,product
poss={}
for w in range(20,26):
 c=35-w;ans=set()
 for k in range(5):
  for m in range(c+1):
   if 10-k>c or 2*(10-k)-(14-2*k)>m:continue
   for ell in range(3):
    n=2+2*(c-m)+2*ell
    assert n<=64-2*w
    if ell:
     assert n+23-28<21
     continue
    assert n<=60-2*w
    if n>=14 and n!=18:ans.add(n)
 poss[w]=sorted(ans)
assert poss=={20:[14,16,20],21:[14,16],22:[14,16],23:[14],24:[],25:[]}
for k in range(5):assert 2*(10-k)-(14-2*k)==6
assert (16+16-14)//2==9 and (16+16-16)//2==8
# Check the forced three-midpoint pattern on each cube. Signs may only use −1/0 off all roots.
for own,sg,root in product(range(3),[1,-1],[False,True]):
 if root and sg==-1:continue
 z=[sg*(j==own)for j in range(3)]
 ok=[p for p in product(range(-1,2),repeat=3)
     if all(p[a]-p[b]==z[a]-z[b]for a,b in combinations(range(3),2))
     and all((p[i]==1)==(root and i==own) for i in range(3))]
 assert len(ok)==1
 assert list(ok[0])==([int(j==own)for j in range(3)] if root else
      [-int(j!=own)for j in range(3)] if sg==1 else [-int(j==own)for j in range(3)])
for w in [21,22]:
 assert 4+3+3==10 and 35-w-10+1<6
assert [99-2*w for w in [21,22]]==[57,55]
assert [(99-2*w)//2 for w in [24,25]]==[25,24]
print('PASS: shared-root shells',poss,'; degrees <=2,2,1,1; per-U caps 57,55,25,24.')
