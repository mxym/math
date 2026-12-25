from itertools import combinations
def matrix(core,table):
 n=len(core);K=list(combinations(range(n),2));B=[14-v.bit_count()for v in core]+[2-(core[i]>>j&1)-(core[i]&core[j]).bit_count()for i,j in K]+list(table.values())
 cols=[]
 for ix,(p,nm)in enumerate(table.items()):
  for s in range(16):
   m=p+s*65536
   if any((m&v).bit_count()>2-((m>>i)&1)for i,v in enumerate(core)):continue
   cols.append([i for i in range(n)if m>>i&1]+[n+k for k,(i,j)in enumerate(K)if(m>>i&m>>j&1)]+[n+len(K)+ix])
 return B,cols
