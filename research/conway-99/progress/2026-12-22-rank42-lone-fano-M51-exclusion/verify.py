"""Replay both supported inequalities and the actual-field demands."""
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import hashlib
import json
import sys
P=Path(__file__).resolve().parent
chart=Path(sys.argv[1]) if len(sys.argv)>1 else P/'chart.json'
C=json.loads(chart.read_text())
target='(3, 39, -2, 5)'
b=C['targets'].pop(target)
source=json.dumps(C,separators=(',',':')).encode()
assert hashlib.sha256(source).hexdigest()=='5eaa465011ebd8669dc0ee434e39dd623755b7908d568695e4db0f519027dc10'
if len(sys.argv)>2:
    assert Path(sys.argv[2]).read_bytes()==source
assert C['n']==23 and len(C['rows'])==222
R=[list(map(Q,row)) for row in C['rows']]
V=list(map(Q,C['targets']['(2, 22, None, None)']))
K=list(map(Q,b))
cert=json.loads((P/'duals.json').read_text())
assert set(cert)=={'50','51'}
assert (9*39-11*3**2)%7==0
for m,e_min,need,upper in [(48,92,122,Q(2822133200,19387449)),(49,99,130,Q(170126699,1554857))]:
    def feasible(e):
        S=2*(m-1)+Q(2*e,m)
        f=Q(4*m,7)
        assert f<=Q(12,28)*S
        return 4*(m-1)+Q(8*e,m)+2*e-Q(4*e*e,m*m)>=f*f/12+(S-f)**2/16
    assert min(e for e in range(m*(m-1)//2+1) if feasible(e))==e_min
    def F(s):
        if s<=4:return s*36
        if s<=8:return 144+(m-24)*(s-4)
        return Q((m+12)*s,2)
    val=[]
    for t in range(2*m//3+1):
        for a in range(t+1):
            b=t-a
            E=max(e_min-3*t,ceil(Q(m*t-F(a)-F(b),4)))
            val.append(m+E+3*max(a,b))
    assert min(val)==need
    M=m+2
    A=R+[V[:-1]+[V[-1]-M]]
    W=cert[str(M)]['weights']
    assert len(W)==len(set(i for i,q in W))==23
    assert all(0<=i<=222 and Q(q)>0 for i,q in W)
    T=[sum(Q(q)*A[i][j] for i,q in W) for j in range(24)]
    assert T[:-1]==[-w for w in K[:-1]]
    assert Q(cert[str(M)]['bound'])==T[-1]+K[-1]==upper
    print(M, 'e>=',e_min, 'actual lower',need,'raw upper',upper)
    if M==51:assert upper<110<need
print('PASS: exactly the M=51 case is excluded.')
