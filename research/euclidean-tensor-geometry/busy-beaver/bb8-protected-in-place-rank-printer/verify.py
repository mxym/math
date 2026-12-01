"""Zero-dependency native checker. Use python3 verify.py; no giant run is simulated."""
from pathlib import Path
from itertools import product
std=Path(__file__).with_name('machine.txt').read_text().strip().split('_')
def sw(q): return {'A':'E','E':'A'}.get(q,q)
assert len(std)==8 and all(len(r)==6 for r in std)
M={(sw(q),str(b)):(int(r[3*b]),{'L':-1,'R':1}[r[3*b+1]],sw(r[3*b+2])) for q,r in zip('ABCDEFGH',std) for b in range(2)}
def put(w,h=0): return {h+i for i,x in enumerate(w) if x=='1'}
def word(a,h,n): return ''.join(str(int(i in a)) for i in range(h,h+n))
def run(q,h,a,n,bounds=None):
 for _ in range(n):
  assert q!='Z'
  if bounds: assert bounds[0]<=h<bounds[1]
  w,d,q=M[q,str(int(h in a))]
  if w:a.add(h)
  else:a.discard(h)
  h+=d
 return q,h
def film(q,h,x,y,z,k,n):
 a=put(x)
 assert run(q,h,a,n,(0,len(x)))==(z,k) and a==put(y)
# Mark-relative positions refer to the exact displayed word, first cell numbered zero.
for f in [('F',3,'101010','101100','F',-1,8),('F',7,'10110010101','10111111100','F',-1,24),
 ('F',0,'010','100','E',-1,5),('F',8,'01100101010','10010101100','Z',6,22),
 ('C',5,'01001110011','11111111100','E',-1,64),
 ('C',7,'1011001110011','1111111111100','E',-1,70),
 ('C',9,'101011001110011','101111111111100','F',-1,72),
 ('F',1,'1010','1100','E',-1,6)]:
 film(*f)
def port(j,R):
 L='1001'+'1010'*j
 return put(L[::-1],-len(L))|put(R)
cold=set()
assert run(sw('A'),0,cold,209)==('E',-9) and cold==put('100'+'1100'*3+'1',-8)
u=3
for _ in range(20):u=3*u+9
assert u==26150883003
F43=3
for _ in range(21):F43=3*F43+9
assert F43==78452649018 and (3*(F43+2)+4)%2==0
flags=['','1','101001','00010101','11001']
for j,r,T in product(range(1,10),range(1,8),flags):
 for e in (2,4):
  n=4*r+e;a=port(j,'1'*n+'00'+T);tail=put(T,n+2)
  if e==2:
   h=-4*j-5
   assert run('C',0,a,12*r+8*j+27)==('E',h)
   out='100'+'1100'*(j-1)+'1'*7+'00100'+'1100'*(r-1)+'0'+T
   assert a==put(out,h+1)
  else:assert run('C',0,a,12*r+30)[0]=='Z'
  assert {x for x in a if x>=n+2}==tail
for j,S in product(range(10),flags):
 a=port(j,'110011'+S)
 if not j:h=-6;n=64;out='1'*9+'00'+S
 else:h=-4*j-4;n=8*j+62;out='1100'*(j-1)+'1'*11+'00'+S
 assert run('C',0,a,n)==('E',h) and a==put(out,h+1)
print('PASS 8 bounded native films; real A/blank entrance at 209; 630 tagged printer/stop cases; 50 framed wall cases; exact first register and seed parity.')
