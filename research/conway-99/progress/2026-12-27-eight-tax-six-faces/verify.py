#!/usr/bin/env python3
"""Zhang, Yongxian. Exact N=0,1 interval certificates for the 17-edge/eight-tax theorem."""
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
import base64,gzip,json
NEW=[[(351,404),(353,403),(364,403),(388,400)]+[None]*5,[(369,390),(381,390)]+[None]*5]
OLD=[[(350,432),(351,432),(353,432),(355,432),(359,432),(363,432),(369,431),(377,422),(388,417)],[(360,390),(362,390),(364,390),(366,390),(370,390),(377,389),(385,389)]]
rows=[(1184,377048,1045),(160,51016,137),(632,212716,411),(1864,646772,1027),(116,45801,19)]
ft=[(0,0,0,1),(1,2,-2,2),(2,3,-4,2),(5,8,-12,4),(2,3,-6,1),(8,12,-30,3),(15,22,-60,5),(4,6,-20,1)]
def check(R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q,cert=None):
    if cert is None:
        cert=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('prices.b64').read_text())))
    expected={(n,l,'none') for n,ls in enumerate(NEW) for l,ran in enumerate(ls) if not ran}
    expected |= {(0,l,'hi')for l in range(4)}|{(0,1,'lo'),(0,2,'lo'),(0,3,'sublo'),(1,0,'lo'),(1,1,'lo')}
    assert set(cert)=={','.join(map(str,key))for key in expected} and len(cert)==19
    # Independent old physical-022 #1 price at D350, N=L=E=0, U>=19 from eight-tax.
    assert ceil(F(2*(32*350-11088-171//8),10))==19
    b=F(3364,243)-F(22045,108)*(-2)+2*(-F(6713,972))-(-F(1694,81))*(-16)-(-F(700,81))*(-7)-F(82,81)*19
    assert b==-F(164,27)<0
    S=8*ar['G018']/2-28294*o-(7*ar['G014']+7*ar['G020']+ar['G024'])/4-ar['G333']-ar['G335']/2+D+ar['G026']/4+ar['G337']/2
    for n,l,tag in sorted(expected):
        c=cert[','.join(map(str,(n,l,tag)))];r=R.copy();k=K.copy()
        lo,hi=OLD[n][l];hi=min(408,hi);Zpair=[171,153][n]
        tax=2*(11088+Zpair//8)*o+10*U-5*N-64*D
        extra=dict(w_min=R['physicalW']+112*E,L8=8*o-2*N-L,N3=3*o-N,oldlo=D-lo*o,oldhi=hi*o-D,L22physical=S)
        for i,(A,B,cc)in enumerate(rows):extra['f22d'+str(i)]=S-F(l,cc)*(A*D-B*o)
        for i,(A,B,C0,T)in enumerate(ft[1:],1):
            low=F(16*A+40*B,T)*D+F(4158*C0,T)*o
            extra['tang0'+str(i)]=ar['G024']+2*U-low
            extra['tangent'+str(i)]=ar['G024']+2772*o-2*g+2*U-low
        if tag in ('hi','lo'):extra['tax8']=tax
        if tag=='sublo':assert (n,l)==(0,3);extra['faceceil']=387*o-D
        r.update(extra);k.update(Nparam=N-n*o,Lparam=L-l*o,Ezero=E)
        good=(so-{'physicalW','fourFields'})|set(extra)
        signed=(eq-{'Dfield','Nfield','LF','Edata','saturated'})|{'Nparam','Lparam','Ezero'}
        z=0*o
        for key,tab,allowed in [('i',r,good),('e',k,signed)]:
            assert len(dict(c[key]))==len(c[key])
            for label,value in c[key]:
                m=F(value);assert label in allowed and (key=='e' or m>0),(n,l,tag,label)
                z+=m*tab[label]
        price=F(c['v'])
        tar=-D if tag=='hi' else D if tag=='lo' else -tax
        assert len(z)==221 and tar-z==price*o,(n,l,tag)
        if tag in ('none','sublo'):assert price>0
        elif tag=='lo':assert ceil(price)==NEW[n][l][0]
        else:assert floor(-price)==NEW[n][l][1]
        print('PASS',n,l,tag,price,len(c['i']),len(c['e']))
    print('PASS six residual (N,L,D) ranges',NEW)
