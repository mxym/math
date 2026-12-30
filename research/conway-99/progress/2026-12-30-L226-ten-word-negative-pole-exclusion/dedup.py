from pathlib import Path
R=[list(map(int,l.split()))for l in Path('pole.rows').read_text().splitlines()]
seen=set()
for s in Path('pole.near').read_text().splitlines():
 i,y,S,*a=map(int,s.split());roles=[32*(1+R[i-1][2*j])+R[i-1][2*j+1]+(0 if (S>>j)&1 else 256)for j in range(10)]
 p=tuple(sorted(tuple(sorted((roles[v],roles[w])))for v in range(1,10)for w in range(v+1,10)if y not in(v,w) and a[v]>>w&1))
 k=i,roles[y],p
 if k in seen:continue
 seen.add(k);print(s)
