import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bank import *
def graph(d):
 S,G=setup(d);K=[[0]*24 for _ in range(24)]
 for i,s in enumerate(S):
  for j in range(i):K[i][j]=K[j][i]=1+G[i][j]
  for u in range(12):K[i][12+u]=K[12+u][i]=8*(s>>u&1)
 return K
def autom(a,b):
 A,B=graph(a),graph(b);c=[[j//12 for j in range(24)]for _ in (0,1)]
 while True:
  table={};n=[]
  for G,r in zip([A,B],c):
   n.append([table.setdefault((r[i],tuple(sorted(Counter(zip(r,G[i])).items()))),len(table))for i in range(24)])
  if Counter(n[0])!=Counter(n[1]):return
  if n==c:break
  c=n
 sets={i:set(j for j in range(24)if c[1][j]==v) for i,v in enumerate(c[0])}
 def f(s,t):
  if not t:yield [s[i]for i in range(24)];return
  p=min(t,key=lambda i:len(t[i]))
  for v in t[p]:
   l={i:{j for j in T if j!=v and A[p][i]==B[v][j]}for i,T in t.items()if i!=p}
   if all(l.values()):yield from f(dict(s)|{p:v},l)
 yield from f({},sets)
