from rim import *
def enum(data):
 p,G,E,L,ud,ee=data
 us=[sorted({m&((1<<18)-1) for k,(r,m) in ud if k and m>>18==1<<j}) for j in range(3)]
 def graph(x):
  g=G
  for j,m in enumerate(x):
   other=sum(1<<(21+k) for k in range(j) if k//2==j//2 or (j-k)%2==0)
   g=add(g,m|(1<<(18+j//2))|other)
  return g
 def rec(x,occupied):
  if len(x)==6:
   if occupied==ee and valid(graph(x)):yield x
   return
  j=len(x)
  for m in us[j//2]:
   if m&~ee or m&occupied or (j==1 and x[0]>m):continue
   # first rung equal -> leaves two possible orientations, canonical lex minimum
   u=x+(m,)
   if j==5 and tuple(u[k^1] for k in range(6))<u:continue
   yield from rec(u,occupied|m)
 return list(rec((),0))
