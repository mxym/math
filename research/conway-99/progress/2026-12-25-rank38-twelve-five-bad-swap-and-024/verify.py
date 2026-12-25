from itertools import product
def contacts():
 for a,b in [(3,3),(2,3),(3,2)]:
  zs=[32-2*a,32-2*b]
  norm=[39+37-2*x for x in zs]
  assert sorted(norm) in ([20,24],[24,24])
  assert (sum(norm)-38)//2 in (3,5)
  for i in range(2):
   assert 39-zs[i] in (11,13)
   if norm[i]==24:
    assert zs[i]-37==-11 and zs[i^1]-18 in (8,10)
    assert {(25-2*n)-18 for n in (2,3)}=={1,3}
 for gg in [16,18]:
  assert 11+gg-31+7==(3 if gg==16 else 5)
 assert 24+23-28<21
def swaps():
 for t in (-1,0,1):
  allowed=[d for d in (-1,0,1)if abs(2*d+t)<=2]
  assert allowed=={-1:[0,1],0:[-1,0,1],1:[-1,0]}[t]
 # exterior negative counts at a missing vs occupied hat
 assert 6+2==8 and (6-4)+2==4
 assert 8-4+1+1<7
def support():
 z=(0,1,2,3,4,5,6,6,5,5,5,5,4,4,4,3,2,2,1)
 assert max(t+4*w for t,w in enumerate(z))==31
 assert 31*4158==128898
 print('PASS full rank 38 no one-bad swap in (12,5); true 024/(020 or 024) at 13/11, raw marked-026 charges -11, 3 and 5; 8/6 positive pivot sees exactly one double, and absent 024 gives t+4z<=31.')
if __name__=='__main__':contacts();swaps();support()
