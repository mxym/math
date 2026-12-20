from double14_combine31 import *
# Use only duplicate exterior permuting copies, not any permutation of the island labels.
G0=[]
for i,j in product(range(2),repeat=2):
 x=tuple(range(4))+(4+i,5-i,6+j,7-j)
 inv=tuple(x.index(k)for k in range(8));G0.append(([cidx[tuple(x[m[inv[z]]]for z in range(8))]for m in C],tuple(y-4 for y in x[4:])))
seen=set();o=[]
for i,j,k in product(range(78),range(78),range(24)):
 if (i,j,k)in seen:continue
 ob={(ai[i],bi[j],di[tuple(v[D[k][u.index(z)]]for z in range(4))])for ai,u in G0 for bi,v in G0}
 assert (i,j,k)==min(ob);seen|=ob;o.append((i,j,k,len(ob)))
open('double14-tail31s.tsv','w').write(''.join(' '.join(map(str,r))+'\n'for r in o))
print(len(o),len(seen))
