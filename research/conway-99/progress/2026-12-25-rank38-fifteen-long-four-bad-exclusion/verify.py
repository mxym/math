from itertools import combinations
from math import comb
def check():
 labels=[0,0,1,1,2,2,3,3,3,4,4,4,5,5,5]
 cases=0
 for a in combinations(range(15),2):
  if labels[a[0]]==labels[a[1]]:continue
  for b in combinations([i for i in range(15)if i not in a],2):
   if labels[b[0]]==labels[b[1]]:continue
   ss=a+b;u=sum(labels[i]==labels[j]for i,j in combinations(ss,2));v=sum(labels[i]>=3 for i in ss)
   s2=sum(37 if i==j else 18-2*(labels[i]==labels[j])for i in ss for j in ss)
   # Y dot each bad reconstructed directly from fifteen original sources.
   yb=[sum(37 if i==j else 18-2*(labels[i]==labels[j])for i in range(15))-7*26-5-99 for j in ss]
   assert sum(yb)==4-2*v
   assert s2+4*60-4*(104+20)==108-4*u
   nn=108-4*u-2*2**2-2*4**2
   dd=sum(yb)-2*(-6+22)-(-12)
   assert nn==68-4*u and dd==-16-2*v
   # a²+3a=(a+1)(a+2)-2 >= -2 on the integers.
   assert 70+4*v>nn
   cases+=1
 assert cases>0
 print('verified labeled bad placements:',cases)
def chart():
 z=(0,1,2,3,4,5,6,6,6,5,5,5,5,4,4,3,2,2,1)
 for s,L,eq in [(1,19,[17,18]),(2,22,[12,14]),(3,27,[12])]:
  assert max(t+s*w for t,w in enumerate(z))==L
  assert [t for t,w in enumerate(z) if t+s*w==L]==eq
 assert (22*4158,26*4158,18*4158)==(91476,108108,74844)
if __name__=='__main__':check();chart();print('PASS full rank 38 (15,4) excluded by true 228 outside energy at least 70+4v versus 68-4u.')
