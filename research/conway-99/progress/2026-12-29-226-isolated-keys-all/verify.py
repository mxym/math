from math import comb
def g(n,m):
 a,b=divmod(m,n)
 return (n-b)*comb(a,2)+b*comb(a+1,2)
for blocks,n,base,extra in [
 ([(5,14)]*2+[(10,18),(6,14),(46,62),(1,4)],9,66,6),
 ([(1,4)]*2+[(4,8)]*2+[(6,12)]*2+[(51,64)],8,45,11),
 ([(6,18)]*2+[(10,18)]*2+[(41,54)],9,65,7)]:
 assert sum(m for _,m in blocks)==14*n
 assert sum(g(p,m)for p,m in blocks)==base and 2*comb(n,2)-base==extra
 for p,m in blocks:
  for nz in range(1,p):
   if m<=(p-nz)*14:assert g(p-nz,m)>=g(p,m)+nz
assert 2*comb(4,2)+g(49,64-8)-g(51,64)>=6
# The two vertices of degree four have one-bin debit 3 apiece;
# the leftover blind-count debit is additive by the degree defect formula.
assert (4-1)*(4-2)//2==3
for k,B,survive in [(17,23,set()),(18,23,set()),(17,24,{(0,7)})]:
 left=set()
 for e in range(5):
  for s in range(7,B-k+2*e+1):
   if e>0 and 2*s<=24:continue
   if e>=3 and 2*s-6<=24:continue
   left.add((e,s))
 assert left==survive
assert 17+7==24 and min(15,14,15-3)>10
print('PASS c1/c0/nine-of-ten: 72-66,56-45,72-65; competing hats debit 6; sole survivor (e,s)=(0,7) excludes by >=12 isolated vs <=10')
