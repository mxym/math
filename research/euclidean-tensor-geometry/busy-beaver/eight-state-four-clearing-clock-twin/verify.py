"""Elementary detour check, standard A blank. No third-party packages."""
ORIGINAL='0RD1RH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ0LE'
TWIN='0RD1RH_1LC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_1LA0RC_1RZ0LE'

def rows(table): return [tuple(row[i:i+3] for i in (0,3)) for row in table.split('_')]
def tick(T,st):
 q,h,ones=st; instr=T[ord(q)-65][h in ones]; w,d,p=instr
 if w=='1':ones.add(h)
 else:ones.discard(h)
 return p,h+(1 if d=='R' else -1),ones
O=rows(ORIGINAL); V=rows(TWIN)
changes=[(q,b) for q in range(8) for b in (0,1) if O[q][b]!=V[q][b]]
assert changes==[(1,0),(6,0)]
for T in [O,V]:
 assert [p for r in T for p in r if p[-1]=='B']==['1RB']
 assert [p for r in T for p in r if p[-1]=='G']==['0RG']
 assert [p for r in T for p in r if p[-1]=='Z']==['1RZ']
# Test both local identities on every arbitrary 7-cell context and either exterior backdrop.
for q in 'BG':
 for mask in range(128):
  tape={j-3 for j in range(7) if mask>>j&1}
  if 0 in tape or ((-1 in tape)!=(q=='B')):continue
  for out in [set(),{-7,4,9}]:
   a=tick(O,(q,0,tape|out));b=(q,0,tape|out)
   for _ in range(3): b=tick(V,b)
   assert a==b
u=('A',0,set());v=('A',0,set());nb=ng=0
for n in range(1,50001):
 q,h,t=u; B=(q=='B' and h not in t);G=(q=='G' and h not in t);nb+=B;ng+=G
 u=tick(O,u)
 for _ in range(1+2*(B+G)):v=tick(V,v)
 assert u==v
 if n==211:assert (nb,ng,n+2*(nb+ng),v[0],v[1])==(3,7,231,'E',-9)
print('Local identities verified. Blank prefix: 211 to 231; 50000 to',50000+2*(nb+ng),'ticks; corresponding full configurations agree.')
