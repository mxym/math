#!/usr/bin/env python3
from pathlib import Path
rows=Path(__file__).with_name('machine.txt').read_text().strip().split('_')
assert len(rows)==8 and all(len(r)==6 for r in rows)
M={q+str(i):r[3*i:3*i+3] for q,r in zip('ABCDEFGH',rows) for i in (0,1)}
def cfg(q,l,r,h=0):return q,h,{h+i-len(l) for i,c in enumerate(l+r) if c=='1'}
def step(st):
    q,h,a=st;w,d,z=M[q+str(int(h in a))]
    if w=='1':a.add(h)
    else:a.discard(h)
    return z,h+(1 if d=='R' else -1),a
def run(s,n):
    for _ in range(n):s=step(s)
    return s
def stop(s,lim):
    for t in range(lim+1):
        if s[0]=='Z':return t,len(s[2])
        s=step(s)
    raise AssertionError('no stop')
def native_reset(b,d,T):
    n=4*b*b+38*b+62
    w=2*b+4
    start=cfg('E','','0'+'1'*(2*b+1)+'0'*d+T)
    f=run(start,4*b+12)
    assert f==cfg('F','','0'+'1'*w+'0'*(d-1)+T,-2)
    h0=f[1]
    f=run(f,(w-1)*(w+6))
    assert f==cfg('F','10'*(w-1),'01'+'0'*(d-w)+T,h0+2*(w-1))
    h0=f[1];f=run(f,7)
    assert f[0]=='F' and f[1]==h0-3
    h0=f[1];f=run(f,8*(b+1))
    assert f[0]=='F' and f[1]==h0-4*(b+1)
    h0=f[1];f=run(f,5)
    assert f[0]=='E' and f[1]==h0-1
    got=run(cfg('E','','0'+'1'*(2*b+1)+'0'*d+T),n)
    exp=cfg('E','','0'+'100'+'1100'*(b+1)+'1'+'0'*(d-2*b-3)+T,-4)
    assert got==exp
def check():
    assert M['C1']=='1RH' and M['H0']=='0LD' and M['H1']=='1RZ'
    for L in ('','0011101'):
        for R in ('','10001001'):
            got=run(cfg('F',L+'10','010'+R),7)
            assert got==cfg('F',L[:-1],(L[-1:] or '0')+'10100'+R,-3)
    for b in range(15):
        for slack in (0,1,2,5):
            for tail in ('','1','10101','011010101'):
                native_reset(b,2*b+6+slack,tail)
    assert stop(cfg('A','',''),500)==(451,13)
    assert stop(cfg('E','','0111'),50000)[1]==43
    s=run(cfg('E','',''),55)
    assert s==cfg('E','','011111',s[1])
    assert run(s,154)==cfg('E','','0'+'100'+'1100'*3+'1',s[1]-4)
    print('240 exact scalar resets, four END2 frames, standard cold (451,13) and scalar b=1 terminal score 43.')
    s=cfg('C','1'*6+'00','1001100')
    for t in range(300000):
        q,h,a=s
        if q=='E' and len(a)==397 and a==set(range(h+1,h+398)):break
        s=step(s)
    else:raise AssertionError('did not obtain first native scalar U_1(1)=198')
    T=4*198*198+38*198+62
    assert run(s,T)==cfg('E','','0'+'100'+'1100'*199+'1',h-4)
    print('C(1,1):',t,'ticks to bare U_1(1)=198,',T,'more ticks to full dense 198-digit input.')
if __name__=='__main__':check()
