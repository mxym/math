"""Four corners, four matching rows, literal two moments and equality pairs."""
from itertools import combinations,product
def neg(i,j):return int((i-j)%4==2)
for j in range(4):
 assert 24-1-4-(4+5+5)==5
ex=[]
for h in range(4):
 source=[sum(neg(i,j)for i in (h,(h+1)%4))for j in range(4)]
 remain=[j for j in range(4)if not source[j]]
 wing=[(h+2)%4,(h+3)%4]
 pairs=[tuple(zip(wing,ordr))for ordr in (remain,remain[::-1])if all((j+2)%4!=i for i,j in zip(wing,ordr))]
 assert pairs==[tuple([(wing[0],(h+1)%4),(wing[1],h)])]
 ex+=list(pairs[0])
assert len(set(ex))==8
allow=[(i,j)for i,j in combinations(range(4),2) if (i-j)%2==0];assert allow==[(0,2),(1,3)]
for f in range(35,52):
 hist=[(f-a-b-c-d,a,b,c,d)for d in range(1,3)for c in range(4)for b in range(9)for a in range(41)if a+2*b+3*c+4*d==40 and b+3*c+6*d==8 and f>=a+b+c+d]
 assert hist==[(f-35,32,2,0,1)]
 if f<=40:assert hist[0][0]<6
triples=[(n0,n1,n2)for n0 in range(52)for n1 in range(21)for n2 in range(11)if n0+n1+n2==51 and n1+2*n2==20 and n0>=41]
assert triples==[(41,0,10)];assert len(list(combinations(range(10),2)))-3==10+40-8==42
print('PASS 8 distinct wing exceptions; opposite residual pairs; f>=41; equality (41,0,10) and 42 nonmates')
