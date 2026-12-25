from itertools import combinations
# Verify unique unordered matched cube partition on the sole actual 016 deck.
cols=(53,77,83,106,154,166,169,212)
pairs=lambda n:list(combinations(range(n),2))
def bm(ls):return sum(1<<i for i in ls)
def bit(x,j):return x>>j&1
splits=[]
for p in combinations(range(8),4):
 if 0 not in p:continue
 P=bm(p)
 for n in combinations(range(8),4):
  N=bm(n)
  if all(sum(bit(cols[j],i)for j in range(8)if bit(N,j)==bit(P,i))==3 for i in range(8)) and all(sum(bit(cols[j],i)for i in range(8)if bit(P,i)==bit(N,j))==3 for j in range(8)):splits.append((P,N))
assert len(splits)==1
# Named differences in basis T1−T0,T2−T0,T3−T0: G=8(I+J).
T=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
def f(i,j):return tuple(a-b for a,b in zip(T[i],T[j]))
def dot(v,w):return 8*(sum(v)*sum(w)+sum(a*b for a,b in zip(v,w)))
assert all(dot(f(i,j),f(i,j))==16 for i,j in pairs(4))
p=[f(0,2),f(0,3),f(2,1),f(3,1)]
assert len(set(p))==4 and [dot(f(0,1),v) for v in p]==[8]*4
# All prior classes, independently computing the two half-costs on all 6 physical pairs
# from disjoint-block raw A-Grams; order with small parity classes 0,3,5,6.
prior=[((5,5,5,5,5,5,5,5),[5,6]),((4,6,6,5,6,5,5,5),[3,4]),((5,5,5,6,6,5,5,5),[4,5,6,7]),((5,6,6,5,6,5,5,6),[2,3,4,5])]
only=[]
for n,ts in prior:
 q=[n[i]for i in (0,3,5,6)];m=[n[7-i]for i in (0,3,5,6)];s=q[0]-m[0];assert all(i-j==s for i,j in zip(q,m))
 w=sum(n)//2;u=[a+b for a,b in zip(q,m)]
 for t in ts:
  v=set()
  for i,j in pairs(4):
   e1,e2,c=4*q[i]-t,4*q[j]-t,2*t-4*s
   d=3*(u[i]+u[j])-2*(e1+e2)+2*c
   y=7*d+2*(u[i]-u[j])**2+u[i]+u[j]
   assert (y+28*s)%4==(y-28*s)%4==0 and (u[i]-u[j])%2==0
   v.add((abs(u[i]-u[j])//2,(y+28*s)//4,(y-28*s)//4))
  if v=={(0,16,30)}:only.append((w,t))
  print(w,t,sorted(v))
assert only==[(22,2)]
print('PASS: unique C8 partition',splits,'; four oriented partners exceed two; full w22,t2 excluded.')
