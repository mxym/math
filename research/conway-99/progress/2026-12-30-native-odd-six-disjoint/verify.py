from itertools import combinations
def cap(s):
 if s<2:return s
 return max(1<<(s-1),2+(1<<(s-2)))
def capline(s):return (1<<(s-2))+2
def allowed(s,u):
 lines=[((1<<(a-1))|(1<<(b-1))|(1<<((a^b)-1)))for a in range(1,1<<s)for b in range(a+1,1<<s)if a^b>b]
 hit=0
 for q in lines:
  if q&u==q:
   if hit&q:return False
   hit|=q
 return True
for s in range(5):
 assert max(u.bit_count()for u in range(1<<((1<<s)-1))if allowed(s,u))==cap(s)
def f(r):
 return max([0,*[c+cap(r+1-c)for c in range(13,r+2,2)]])
assert [f(r) for r in range(12,18)]==[13,14,16,17,21,29]
print('PASS exact maximum sizes for line-disjoint parity-check columns, s=0..4:',[cap(s)for s in range(5)])
print('PASS all-radius native odd-family maxima allowed by the bound at r=12..17:',[f(r)for r in range(12,18)])
