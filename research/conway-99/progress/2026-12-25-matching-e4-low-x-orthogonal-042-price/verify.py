from fractions import Fraction as Q
def verify(x,E):
 assert all(2*v-sum(x[j]for j in range(len(x))if tuple(sorted((i,j)))in E)==1 for i,v in enumerate(x))
 s=sum(x);return s,6*s-s*s
for x,E,s in [([Q(1,2)],set(),Q(1,2)),([1,1],{(0,1)},2),([Q(3,2),2,Q(3,2)],{(0,1),(1,2)},5),([2,3,3,2],{(0,1),(1,2),(2,3)},10),([5,3,3,3],{(0,1),(0,2),(0,3)},14)]:
 a,b=verify(x,E);assert a==s and (b<0)==(s>6)
assert (Q(70,3)-Q(42,4))*Q(6,7)==11
assert [11-6*h for h in [2,3]]==[-1,-7]
print("PASS: physical 042 midpoint norm/angles, all component tests and exact inverse prices.")
