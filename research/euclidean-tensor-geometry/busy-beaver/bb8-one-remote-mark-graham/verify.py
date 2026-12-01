#!/usr/bin/env python3
from pathlib import Path
rows=Path(__file__).with_name('machine.txt').read_text().strip().split('_')
assert rows==['0RD1RH','1RC0RG','1RA1RC','0LE0LD','0LF1LE','1RB1LF','0LD0RC','1RZ0LE']
physical={q+str(i):r[3*i:3*i+3] for q,r in zip('ABCDEFGH',rows) for i in (0,1)}
def flip(q):return {'A':'C','C':'A'}.get(q,q)
M={flip(k[0])+k[1]:v[:2]+flip(v[2]) for k,v in physical.items()}
def cfg(q,L,R,h=0):return q,h,{h+i-len(L) for i,c in enumerate(L+R) if c=='1'}
def step(st):
    q,h,o=st;w,d,z=M[q+str(int(h in o))]
    if w=='1':o.add(h)
    else:o.discard(h)
    return z,h+(1 if d=='R' else -1),o
def aligned(st,q,raw):
    return st==cfg(q,'',raw,st[1])
def runs(ds):return '0'+'00'.join('1'*i for i in ds)
def film(q,left_near,right,n,z,hh,word):
    a={i-len(left_near):c for i,c in enumerate(left_near[::-1]+right)};h=0
    for _ in range(n):
        w,d,q=M[q+a[h]];a[h]=w;h+=1 if d=='R' else -1
    assert (q,h,''.join(a[i] for i in sorted(a)))==(z,hh,word)
def until(s,check,cap=100000):
    for t in range(cap+1):
        if check(s):return t,s
        s=step(s)
    raise AssertionError('missed native checkpoint')
def check_films():
    # True physical A, logical C, on the ordinary unmarked native prefix.
    s=cfg('C','','');lo=hi=0
    for _ in range(211):
        lo=min(lo,s[1]);hi=max(hi,s[1]);s=step(s)
    assert s==cfg('E','',runs([1,2,2,2,1]),-9) and max(s[2])==7 and lo>=-9 and hi<=10
    # Left mark on E0: 100 (physical cells -3..-1) should originally be 001.
    film('E','100','0',7,'E',-3,'0100')
    film('F','11'+'01'*6+'0','010',31,'E',-15,'0'+'1100'*3+'11100')
    film('F','100','1101111',29,'E',-3,'0'+'1'*8+'0')
    # Parametric even-register exhaustion uses only these concrete swaths for fixed k=3.
    for u in range(5,19):
        s=cfg('E','','0'+'1'*(2*u)+'0'*10+'1');n=u-2
        until(s,lambda v:aligned(v,'E',runs([2,2,2,3]+[2]*n+[1])))
    # F pair, with a free left frame. Last 1-run and its enclosing zeroes are right framing.
    for m in range(3,11):
        for l in ('','00111'):
            right='1'*m+'00100'+'1100101';leftnear='001'+l
            s=cfg('F',leftnear[1:][::-1],leftnear[0]+right)
            outleft='0011'+l;outr='1'*(m+2)+'00'+'1100101'
            def good(st):
                return st==cfg('F',outleft[1:][::-1],outleft[0]+outr,st[1])
            until(s,good,300)
    # The isolated zero in the 29-tick endpoint must be retained. Compose
    # pairsGap, oddFold and MCS on true small W and both exterior choices.
    for W in (8,10,12,14):
        Y=2*W;Q=3*Y+14
        for m in (4,6):
            final='0'+'1'*Q+'0'*6+'1100'*(m-1)+'1'
            s=cfg('F','1','110'+'1'*W+'0000'+'1100'*m+'1')
            until(s,lambda v:aligned(v,'E',final),200000)
    # The remaining laneFour/P2_zero endpoint has a zero digit, not an
    # all-positive list: the first of its m-2 digits is 0.
    for c2 in (3,5,7):
        m=7;R='1100'+'1'*(2*c2+6)+'0000'+'1100'*(m-3)+'1'
        s=cfg('C','1001'[::-1],R)
        expected=runs([9,2*c2+4,0]+[2]*(m-3)+[1])
        until(s,lambda v:aligned(v,'E',expected),1200)
    # Concrete low-parameter versions of the collision + D_gen + MCS endpoint.
    for p,t in [(1,1),(3,1),(1,2),(5,2),(3,3)]:
        v=(p+3)*3**t-3;P=1+3*v
        s=cfg('E','1',runs([p,2*t,0,0,1]))
        until(s,lambda a:aligned(a,'E','0'+'1'*P+'0'*10+'1'),2000000)
def phases(D,z):
    Q=5**D;M=4*Q
    def f(x):return ((15*pow(3,x+2,2*M)-9)//2)%M
    u=0
    for _ in range(2*D):u=f(u)
    vs=(u,f(u));assert vs[0]%2==0 and vs[1]%2==1 and f(vs[1])==vs[0]
    T=8716961001
    K=((3*z+2)*pow(3,T-z+1,2*Q)-9)%(2*Q)
    k=K%Q;kp=K%2;be=kp;m=Q;word=[]
    for i in range(D):
        r=k%5;word.append(str(r))
        if r==3:return ''.join(word)
        e={0:3,1:2,2:1,4:3}[r];m//=5
        k,kp,be=(vs[be]+1-k+k//5-e)%m,be,(be+1-kp+int(r in (1,2)))%2
    raise AssertionError('inadequate precision before stop')
def main():
    check_films()
    z=1693246;F=(15*3**20-9)//2;T=F//3
    assert F==26150883003 and T==8716961001 and 7-2*T-11-4*z==-17440694990
    assert 3*(5*3**21-3)//2==78452649018
    w='12140220144242210004411224442210442002142004101420020114400144212403'
    assert len(w)==68 and w.count('3')==1 and w[-1]=='3'
    assert phases(80,z)==w==phases(90,z)
    print('Physical 211-tick boot; 7/31/29-tick native frame leaves; canonical prefix and final P2_zero checks; 14 even resets and 16 two-gap leaf compositions passed.')
    print('Single supplied 1 at',7-2*T-11-4*z,'; 67 returns then terminal H0:',w)
if __name__=='__main__':main()
