"""Exact nonnegative-column bound; no optimizer."""
from itertools import product
from math import comb
from pathlib import Path
import json
gap,cert=json.loads(Path(__file__).with_name('prices.json').read_text())
assert len({i for i,v in cert})==len(cert) and all(type(i)==type(v)==int and 0<=i<912 for i,v in cert)
D=dict(cert);m=6;mask=(1<<m)-1
J=('J',0,0,0,0);E=('E',0,1,0,0)
R=[J,E]
for j,l,s,a in product(range(8),range(3),[-1,0,1],range(m+1)):
    if (s==0)!=(a==0):continue
    c=[j+l-4-s*k for k in range(max(0,a+3-m),min(a,3)+1)]
    if min(c)>=-2 and max(c)<=2:R.append(('v',j,l,s,a))
assert len(R)==129
rhs=[19,2,99,5*m,7*m,1,2*comb(m,2)+m*m//4,max(comb(m,2),12*comb(m,2)-4*m*m),comb(m,3)]
def val(vals,off=0):return sum(v*D.get(i+off,0) for i,v in enumerate(vals))
def base(t):return -2 if t!='v' else 0
def c2(t,j,l,s,a):return 0 if t!='v' else sum(comb(a,k)*comb(m-a,3-k) for k in range(max(0,a+3-m),min(a,3)+1) if j+l-4-s*k==2)
upper=0;cols=0
for i,(t,j,l,s,a) in enumerate(R):
    c2p=comb(a,2)
    common=[t=='J',t=='E',1,a*(s==1),a*(s==-1),l==2,c2p,c2p,c2(t,j,l,s,a)]
    selfrow=[14,j,l,38-j+12*(t=='J'),4-l+12*(t=='E'),a*(-8-4*(base(t)+s)),(m-a)*(-8-4*base(t))]
    px=val(common)-val(selfrow,9+7*i)
    upper+=99*max(0,px);cols+=1
def directed(i,r,s,h):
    t,j,l,g,a=r;u,d,e,gs,b=s
    return val([1,u=='J',u=='E',d,e,base(u)*a+gs*h,base(u)*(m-a)+gs*(b-h)],9+7*i)
for i,r in enumerate(R):
    t,j,l,s,a=r
    for k in range(i,len(R)):
        v,g,ll,f,b=R[k]
        if t=='J' and not g or t=='E' and not ll:continue
        if t!='E' and v!='E' and ((l==2 and ll>0) or (ll==2 and l>0)):continue
        for h in range(max(0,a+b-m),min(a,b)+1):
            x=(1<<a)-1
            y=((1<<h)-1)|(((1<<(b-h))-1)<<a)
            high=lambda s,x:x if s>0 else (mask^x if s<0 else 0)
            H=high(s,x);G=high(f,y)
            if H&G and H|G!=mask:continue
            z=directed(i,r,R[k],h)+directed(k,R[k],r,h)
            upper+=693*max(0,z);cols+=1
for row,sg in [(6,1),(7,-1),(8,1)]:upper+=693*max(0,sg*D.get(row,0));cols+=1
demand=val(rhs)
assert cols==5836 and len(D)==656 and demand-upper==gap==526255
print('PASS: 129 station roles, 5704 edge roles, 3 slacks, 912 rows, 656 prices, demand',demand,'upper',upper,'gap',gap)
