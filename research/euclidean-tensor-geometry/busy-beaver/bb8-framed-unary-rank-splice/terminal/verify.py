#!/usr/bin/env python3
from pathlib import Path
rows=Path(__file__).with_name('machine.txt').read_text().strip().split('_')
assert len(rows)==8 and all(len(row)==6 for row in rows)
T={q+str(i):row[3*i:3*i+3] for q,row in zip('ABCDEFGH',rows) for i in (0,1)}
def run(q,L,R,cap):
    a={i-len(L) for i,x in enumerate(L+R) if x=='1'};h=0
    for n in range(cap+1):
        if q=='Z':return n,len(a)
        w,d,z=T[q+str(int(h in a))]
        if w=='1':a.add(h)
        else:a.discard(h)
        h+=1 if d=='R' else -1;q=z
    raise AssertionError('unexpected missed crossing')
def window(q,L,R,n):
    a={i-len(L):x for i,x in enumerate(L[::-1]+R)};h=0
    for _ in range(n):
        w,d,z=T[q+a[h]];a[h]=w;h+=1 if d=='R' else -1;q=z
    return q,h,''.join(a[i] for i in sorted(a))
def check():
    assert T['G1']=='0RH' and T['H1']=='1RA' and T['H0']=='1RZ'
    # Exactly the continuing fixed windows in the shared list clearing.
    for q,L,R,z,l,r,n in [('A','','001','E','','100',4),('A','','000','F','','100',4),
        ('F','101','010','F','','101100',7),('F','00','010','E','0','0100',5)]:
        assert window(q,L,R,n)==(z,len(l)-len(L),l[::-1]+r)
    # Armed close: F on zero with 110 on its right, head finishes on cell 4.
    assert window('F','','0110',4)==('Z',4,'1001')
    cold=[run(q,'','',100) for q in 'ABCDEFGH']
    assert cold==[(48,4),(11,2),(26,3),(25,3),(24,3),(23,3),(26,3),(1,1)]
    print('all eight blank starts:',cold)
    for b,j in [(0,0),(1,0),(2,0),(3,0),(1,1)]:
        z=3*b+9 if j==0 else (15*3**(b+2)-9)//2
        a=run('A','1'*(2*b+1)+'0','1'*(2*j)+'01011001',1000000)
        c=run('C','1'*(2*b),'1'*(2*j+2)+'01011001',1000000)
        assert a[1]==2*z+7
        if j:assert c==(a[0]+2,a[1])
        else:assert c[0]==3
        print('b,j',b,j,'A ticks/ones',a,'C ticks/ones',c)
if __name__=='__main__':check()
