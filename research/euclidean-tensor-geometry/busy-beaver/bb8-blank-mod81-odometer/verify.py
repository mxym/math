#!/usr/bin/env python3
"""Exact framed films. X denotes an entire untouched block of n ones (n>=0).
The check uses physical one-symbol rules, not a cap-based estimate of huge ranks.
"""
from pathlib import Path
T={s+str(b):r[3*b:3*b+3] for s,r in zip('ABCDEFGH',Path(__file__).with_name('machine.txt').read_text().strip().split('_')) for b in (0,1)}
assert len(T)==16 and T['H0']=='1RZ'
def ones(k,N): return ('1001'+'1010'*k,'1100'+'1100'*N+'1')
def kcfg(k,N): return '0100'+'1'*(8*k+6)+'0000'+'1100'*(N-k-1)+'1'
def finite_tape(l,r):return {i-int(len(l)):v for i,v in enumerate(l[::-1]+r)}
def sparse(l,r):return {i for i,v in finite_tape(l,r).items() if v=='1'}
def tick(q,h,b):
 w,d,s=T[q+str(int(h in b))]
 if w=='1':b.add(h)
 else:b.discard(h)
 return s,h+(1 if d=='R' else -1)
def plain():
 q,h,b='A',0,set()
 for t in range(488):
  if t==449:assert q=='C' and b=={h+j for j in sparse(*ones(0,4))}
  if t==487:assert q=='E' and b=={h+j for j in sparse('',kcfg(0,4))}
  q,h=tick(q,h,b)
 print('standard blank: E(0,4) at 449; K([0,1,1,1],3,0) at 487')
def film(l,r,s,h1,out,cost,passes):
 # The left side l is nearest-first. The whole displayed word is the frame.
 v=finite_tape(l,r);q,h='C',0;word=[];paid=0
 for _ in range(cost+len(passes)):
  bit=v[h]  # KeyError if either unknown exterior is read
  if bit=='X':
   w,d,qs=T[q+'1']; assert w=='1' and q==qs
   word.append(q+d); h+=1 if d=='R' else -1
   continue
  w,d,q=T[q+bit];v[h]=w;h+=1 if d=='R' else -1;paid+=1
 assert (q,h,paid,word)==(s,h1,cost,passes),(q,h,paid,word)
 assert ''.join(v[i] for i in sorted(v))==out
def schemas():
 # No unexamined coordinates or pretend halts are used to close the frames.
 film('100110','110011','C',-2,'100111111100',38,[])
 film('10010000','110011','E',-6,'00010011111100',38,[])
 sw='AR FL AR FL AR EL AR EL'.split()
 film('10011010','111X111000011','C',-4,'10011111111X111111100',124,sw)
 film('10011000','111X111000011','E',-8,'01001111111X111111100',124,sw)
 print('two 38-tick films; both unary schemas: 124 + 8*len(X) ticks, no exterior reads')
def regular():
 for k in range(11):
  for N in (k+1,k+4,k+9):
   b=sparse(*ones(k,N));q,h='C',0
   for _ in range(32*k*k+92*k+38):q,h=tick(q,h,b)
   assert q=='E' and b=={h+i for i,v in enumerate(kcfg(k,N)) if v=='1'}
 print('33 concrete full maps match their derived time and final tape')
def core():
 # Every finite winRun primitive in the cited CoreRules.lean. Left side near-first.
 rows=[('A','','001','E','','100',4),('A','','000','F','','100',4),
       ('F','101','010','F','','101100',7),('F','00','010','E','0','0100',5),
       ('F','01','01000','F','','1010000',6),('F','0','1101','C','1001','1',5)]
 for s,L,R,z,l,r,n in rows:
  v=finite_tape(L,R);h=0;q=s
  for _ in range(n):
   key=q+v[h];assert key!='C1' and q not in 'HI'
   w,d,q=T[key];v[h]=w;h+=1 if d=='R' else -1
  assert (q,h,''.join(v[i] for i in sorted(v)))==(z,len(l)-len(L),l[::-1]+r)
 print('all six fixed core windows use only the preserved seven-state engine')
def residue():
 k=4;a=[]
 for _ in range(81):a.append(k);k=(37-2*k)%81
 assert len(set(a))==81 and k==4 and a.index(1)==69
 print('mod 81: period 81; first k_i=1 at i=69, with k_0=4')
if __name__=='__main__':plain();schemas();regular();core();residue()
