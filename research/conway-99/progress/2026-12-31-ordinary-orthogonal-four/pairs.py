from fields import *
# integer Gram [[K,W],[W,56/63]] in one normalization
rows=[[27*(i==j)+1-9*(G[i]>>j&1) for j in range(16)]+[w[i]for w in V] for i in range(16)]+[w+[F(56,63)*(i==j)for j in range(5)]for i,w in enumerate(V)]
inv0=inv(rows);den=lcm(*(t.denominator for r in inv0 for t in r));ii=[[int(v*den) for v in r]for r in inv0];cs=[]
for m in X:
 for z in X[m]:
  v=[1-9*(m>>j&1) for j in range(16)]+[2*a for a in z];w=mv(ii,v);ro=28*den-dot(w,v);assert ro>=0
  cs.append((m,z,v,w,ro))
f=Path('pair5-'+sys.argv[1]+'.dat').open('w')
print(len(cs),file=f)
for m,z,*_ in cs:print(m,sum((v+1)*3**i for i,v in enumerate(z)),file=f)
for i,(m,z,v,w,r)in enumerate(cs):
 ss=[]
 for m2,z2,v2,w2,r2 in cs[:i+1]:
  off=dot(v,w2);mn=pc(m&m2);allowed=0
  for e in (0,1):
   if mn>2-e or e and (any(a*b>0 for a,b in zip(z,z2))or any(G[k]&(m|m2)for k in range(16)if (m&m2)&(1<<k))):continue
   if ((1-9*e)*den-off)**2<=r*r2:allowed|=1<<e
  ss.append(str(allowed))
 print(''.join(ss),file=f)
