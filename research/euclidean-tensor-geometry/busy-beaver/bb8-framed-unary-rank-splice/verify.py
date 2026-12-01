#!/usr/bin/env python3
from pathlib import Path
rows=Path(__file__).with_name('machine.txt').read_text().strip().split('_')
assert len(rows)==8 and all(len(s)==6 for s in rows)
T={q+str(b):row[3*b:3*b+3] for q,row in zip('ABCDEFGH',rows) for b in (0,1)}
def frame(L,R):return {i-len(L):v for i,v in enumerate(L+R)}
def step(q,h,a,blocked=None):
    if blocked is not None:assert h<blocked,'read protected suffix'
    w,d,q1=T[q+a[h]];a[h]=w
    return q1,h+(1 if d=='R' else -1)
def check_actions():
    assert [T[x] for x in ('A1','A0','C1','G0','D1','D0','E1','G1')]==[
       '1RA','1RC','1RG','0LD','0LD','0LE','1LE','0RA']
    for q,bit,new,d in [('A','1','1','R'),('D','1','0','L'),('E','1','1','L')]:
        assert T[q+bit]==new+d+q
def splice(b,j,cent):
    assert b>=j;p=2*b+1;m=2*j
    L='00'+'1'*(p-1) if cent else '00'+'1'*p+'0'
    R='1'*(m+2 if cent else m)+'010'
    a=frame(L,R);q='C' if cent else 'A';h=0
    for _ in range(2*m+p+6+2*cent):q,h=step(q,h,a)
    assert q=='E' and h==-len(L)+1
    assert ''.join(a[x] for x in sorted(a))=='00'+'1'*p+'0'*(m+4)
def checker(b,j,lim):
    # Only tiny universal-core instantiations are run here. The initial frame
    # on the left provides more blanks than needed at these parameters.
    p=2*b+1;m=2*j;L='0'*200+'1'*p+'0';protected=m+7
    R='1'*m+'0101100'+'1011010'
    a=frame(L,R);q,h='A',0
    for _ in range(2*m+p+6):q,h=step(q,h,a,m+3)
    if j==0:z=3*b+9
    elif j==1:z=(15*3**(b+2)-9)//2
    else:raise AssertionError()
    endpoint=protected-(1+(2*z+1)+(2*j+6));word='0'+'1'*(2*z+1)+'0'*(2*j+6)
    # For j=1 this interval may exceed the small fixed original left frame.
    low=min(min(a),endpoint-8);a.update((i,'0') for i in range(low,min(a)))
    for t in range(lim+1):
        if q=='E' and h==endpoint and all(a[h+i]==s for i,s in enumerate(word)):
            assert all(a[i]=='0' for i in range(low,h));return t
        q,h=step(q,h,a,protected)
    raise AssertionError('native clearing check did not finish')
if __name__=='__main__':
    check_actions()
    for j in range(7):
        for b in [j,j+1,j+4,2*j+13]:
            for cent in [False,True]:splice(b,j,cent)
    print('56 framed native A/C splices, all tape cells, no exterior reads')
    ticks=[checker(b,j,2000000) for b,j in [(0,0),(1,0),(2,0),(1,1)]]
    print('native post-splice clearing ticks for (b,j)=(0,0),(1,0),(2,0),(1,1):',ticks)
