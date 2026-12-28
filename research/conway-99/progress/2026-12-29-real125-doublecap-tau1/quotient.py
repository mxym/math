from collections import Counter
import itertools
def sig(ls):
 C,G,ca,cb,pr,ps,mr,mb,L,*a=map(int,ls.split()[1:]);assert len(a)==37
 maps=[]
 for rot in range(10):
  for dr in (1,-1):
   a0=[(2*i,3+i)for i in range(5)]+[((2*i-1)%10,8+i)for i in range(5)];tab=dict(a0);sw=rot%2
   p={v:tab[(rot+dr*k)%10]for k,v in a0};p.update({0:0,1:1,2:2})
   cc=tuple(sorted((min(p[i],p[j]),max(p[i],p[j]))for i in range(2,13)for j in range(2,i)if a[i]>>j&1))
   for sx in (0,1):
    t=tuple(sorted(((i>=25)^sw, bool(L>>i&1)^sx, int(i in (13,14,25,26)), sum(1<<p[j] for j in range(3,13)if a[i]>>j&1))for i in range(13,37)))
    maps.append((cc,t))
 return min(maps)
d={};bb=Counter()
for i,l in enumerate(open('layouts.txt')):
 k=sig(l);d.setdefault(k,[]).append(i)
with open('orbits.txt','w')as f:
 for row in d.values():print(*row,file=f);bb[int(row[0]>=1324)]+=1
print('orbits',len(d),bb,Counter(map(len,d.values())))
