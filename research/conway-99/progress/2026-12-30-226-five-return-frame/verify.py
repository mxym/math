from collections import Counter
from labels import S,K,words,canon,masks
def main():
 H=372
 assert 2079-5*H-(2*H)//4==33
 th=Counter(); rh=Counter(); reps=0
 for w,k in words():
  if w!=min(canon(tuple(w[j] for j in m)) for m in masks):continue
  c=sum(w[S.index((a,b))]==w[S.index((b,a))] for a,b in K)
  th[c]+=1;reps+=1
  for m in range(256):
   if m.bit_count()<5:continue
   occupied=tuple(i for i in range(4) if (m>>(2*i))&3)
   assert len(occupied)>=3 and any(((m>>(2*i))&3)==3 for i in range(4))
 assert th=={0:3334,1:1799,2:494,3:54,4:10}
 print('seven/twenty lookups 2079, 5H and 2H; minimum 25-field frames at g=7944:',33)
 print('all parent orbits',reps,'equal-private-corner distribution',sorted(th.items()),'necessary survivors',th[0]+th[1])
if __name__=='__main__':main()
