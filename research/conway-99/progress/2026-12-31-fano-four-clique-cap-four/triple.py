"""Signed three-way support of the complete genuine Fano charts."""
import argparse,collections,pathlib,struct
if not __debug__:raise RuntimeError('assertions must be enabled')
p=argparse.ArgumentParser();p.add_argument('--workdir',required=True);a=p.parse_args()
h=collections.Counter()
with (pathlib.Path(a.workdir)/'fn6positri.raw').open('rb')as f:
 while s:=f.read(40):
  k,j,t,m,p,n,q,b,r,c=struct.unpack('=10I',s);g=struct.unpack('='+str(m)+'I',f.read(4*m));S=(p|n,q|b,r|c)
  def u(i,j):return sum(1 for v in range(m)if S[j]>>v&1 and not S[i]>>v&1 and not g[v]&S[i])
  U=tuple(u(i,j)for i,j in ((0,1),(0,2),(1,2)));assert all(v in (0,2)for v in U) and U[0]==2*(k>=154)
  ne=sum(U)//2;a=(p&q&r).bit_count();b=(n&b&c).bit_count();assert m==30+a+b
  h[ne,a,b]+=1
want={(0,0,1):344,(0,1,0):1286,(0,1,1):380,(1,1,1):3617,(2,1,1):5150,(3,0,1):1168,(3,1,0):3516,(3,1,1):104}
assert dict(h)==want
print('PASS: 15565 complete three-field charts; 6314 common singles, 9251 opposite-sign pairs; all 8767 mixed-heavy triangles have two.')
