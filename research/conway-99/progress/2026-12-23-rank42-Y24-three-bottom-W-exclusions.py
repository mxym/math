from fractions import Fraction as Q
from pathlib import Path
import sys,hashlib
def station_check(frame,tar):
    src=Path(frame).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\x00'+src).hexdigest()=='9656c4703ea49f76558a0563ec56006488f6f672'
    prefix=src.decode().split('# Homogeneous traceless physical quadratic tensor.')[0]
    save=sys.argv;sys.argv=[frame,tar];D={'__name__':'_nine'};exec(prefix,D);sys.argv=save
    extra="""keys=[(1,23),(1,25),(2,30),(2,32),(3,33),(3,35),(4,44)]
for rel in [(-1,5,-1,1,-3,3,0),(-4,2,2,1,0,0,3)]:
 v=[0]*(n+3)
 for (a,k),m in zip(keys,rel):
  u,c,b=stock[a,k];v[X]+=m*F(a,9)*u;v[Y]+=m*F(a,9)*c;v[ONE]+=m*F(a,9)*b
  for z,j in by[a,k].items():v[j]+=m*z
 v=sm.Matrix([v]); assert v-v[:,list(piv)]*R[:len(piv),:]==sm.zeros(1,n+3)
print('BOTH EXTRA G IDENTITIES PASS',n,len(piv))
"""
    exec(extra,D)

def energy_factor(t,W):
 n=[W-99,Q(W+t,2)+1,Q(3*W+5*t,4)-7,4,2-Q(t,2),3,t]
 wt=[2,8,4,2,12,6,12]; a=[-1,5,-1,1,-3,3,0];b=[-4,2,2,1,0,0,3]
 w=[Q(x,y)for x,y in zip(n,wt)]
 I=sum(x*y*y for x,y in zip(w,a));J=sum(x*y*z for x,y,z in zip(w,a,b));K=sum(x*y*y for x,y in zip(w,b))
 q=w[0]-w[0]**2*(K*a[0]**2-2*J*a[0]*b[0]+I*b[0]**2)/(I*K-J**2)
 return q

def run():
    out={}
    for t,W in [(0,556),(1,557),(4,558)]:
        q=energy_factor(t,W);F0=W-99;cases=[]
        for E in range(0,min(F0,2*(W-360-3*t))+1,2):
            RR=2*(W-360-3*t)-E
            if 17*(4-t)+38*RR>308298-500*W-797*t:continue
            V=Q(7,3)*(34*F0-9*RR);assert V>0
            for T in range(646,min(1275,656+3*t+E)+1):
                D=14*T-9044
                cap=14*(W+t)*D-V**2/q
                if cap>=0:cases.append((E,RR,T,cap))
        print(t,W,cases)
        out[t]=cases
    assert out[0]==out[4]==[]
    assert len(out[1])==1
    E,R,T,cap=out[1][0];assert (E,R,T)==(388,0,1047)
    assert 106 < cap/98 < 107
    assert all((84*d+36*(557+1)-22542>0) for d in range(30,51))
    # B has 228 edges/456 incidences. RMS norm sqrt(456) < 107/5.
    assert Q(107,5)**2>456
    for deficit in ((1,1,1),(2,1),(3,)):
        nine=51-len(deficit)
        M=sum((nine-(9-v))*v*v for v in deficit)
        assert 98*M>cap
    for Delta in range(10,30):
        low,r=divmod(456-Delta,50)
        var=Delta**2+50*low**2+(2*low+1)*r-Q(456**2,51)
        gap=51-Delta-min(Delta,Q(107,5))
        assert gap>0 and 98*gap*var>cap
    print('VERIFIED three complete LOWER layers')
if __name__=='__main__':
    if len(sys.argv)>1:station_check(*sys.argv[1:])
    run()