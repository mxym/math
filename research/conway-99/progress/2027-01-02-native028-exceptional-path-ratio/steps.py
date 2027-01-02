from strips import *
def steps(bits,e,p1,p2):
 n1=2*e-p1;n2=len(bits);E=layout(e,p1);E2=layout(e,p2)
 g=graph(n1,n2,E,E2,bits)
 i=sum(v.bit_count() for v in bits)-(4*n1+2*e-4*(14-n2))
 if i<0:return False
 for x in range(n1):
  o=sum(x in ab for ab in E); N=[v for v in bits if v>>x&1];j=4+o-len(N)
  if j<0 or j>14-n2: return False
  # codegrees to other old roots; includes contributions from own old shore too
  used=sum((g[x]&g[y]).bit_count() for y in range(n1) if x!=y)
  if used+max(0,3*j-i)>2*(n1-1)-o:return False
 return True
def trfull(bits,n):
 return [sum((v>>i&1)<<j for j,v in enumerate(bits)) for i in range(n)]

