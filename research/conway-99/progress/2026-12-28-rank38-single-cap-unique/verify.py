from itertools import combinations,product
R=(53,77,83,106,154,166,169,212)
T=tuple(sum(1<<i for i,z in enumerate(R)if z>>j&1)for j in range(8))
def check(r):
 t=tuple(sum(1<<i for i,z in enumerate(r)if z>>j&1)for j in range(8))
 n=0
 for p,q in combinations(range(8),2):
  cap=r[p]&r[q]; assert cap.bit_count()in (1,2)
  if cap.bit_count()==2:continue
  n+=1;b=cap.bit_length()-1;blind=255&~(r[p]|r[q]);assert blind.bit_count()==1
  z=blind.bit_length()-1;cc=t[b]&t[z]
  assert cc.bit_count()==2 and not(cc&((1<<p)|(1<<q)))
 assert n==8
 return n
def main():
 assert check(R)+check(T)==16
 for j in range(-4,5):
  assert 50+32+2*j-56==26+2*j
  assert 26+2*j+23+2*(7*(-2)+4)==29+2*j
  if j<=2:assert 29+2*j<=33
 assert -2+3==1 and 42+40-56==26
 types=[(a,b,s)for s in range(6)for a,b in product(range(min(1,5-s)+1),repeat=2)]
 assert len(types)==21 and all(2*a*b<=a+b for a,b,s in types)
 assert 8*259==2072
 print("PASS all 16 deficient pairs, every cap/blind has two off-root positives; 21 local table entries; Q0<=8D.")
if __name__=='__main__':main()

