#!/usr/bin/env python3
"""Seven-active-state BB(8) research intermediate; no Busy Beaver lower bound."""
from pathlib import Path
rows=Path(__file__).with_name("machine.txt").read_text().strip().split("_")
T={q+str(i):row[3*i:3*i+3] for q,row in zip("ABCDEFGH",rows) for i in (0,1)}
assert len(rows)==8 and all(len(s)==6 for s in rows) and T["H0"]=="1RZ"
assert all(T[q+str(i)][2] in 'ABCDEFG' for q in 'ABCDEFG' for i in (0,1))
def cells(L,R):return {i-len(L):v for i,v in enumerate(L[::-1]+R)}
def sparse(L,R):return {i for i,v in cells(L,R).items() if v=='1'}
def sw(q,h,a):
    w,d,z=T[q+str(int(h in a))]
    if w=='1':a.add(h)
    else:a.discard(h)
    return z,h+(1 if d=='R' else -1)
def raw(ds):return '0'+'00'.join('1'*x for x in ds)
def check_blank():
    a=set();q='A';h=0
    for t in range(623):
        if t==449:assert q=='C' and a=={h+i for i in sparse('1001','1100'*5+'1')}
        if t==622:assert q=='E' and a=={h+i for i in sparse('',raw([1,15,0,2,2,1]))}
        q,h=sw(q,h,a)
    k=(45*3**24-5)//2
    assert k==6354664570820 and k%2==0
    print('standard A blank t=449,622; composed first list length:',k)
def film(q,L,R,n,z,dh,out,passes=()):
    a=cells(L,R);h=0;seen=[];ordinary=0
    for _ in range(n+len(passes)):
        b=a[h]  # KeyError if an unexamined exterior cell would be read.
        if b=='X':
            w,d,z1=T[q+'1'];assert w=='1' and z1==q;seen.append(q+d)
        else:
            w,d,z1=T[q+b];a[h]=w;ordinary+=1
        q=z1;h+=1 if d=='R' else -1
    assert (q,h,ordinary,seen)==(z,dh,n,list(passes))
    assert ''.join(a[i] for i in sorted(a))==out
def check_films():
    film('C','100100','110011',21,'E',-5,'001111111001')
    film('C','10011010','110011',24,'F',-8,'01011111111001')
    film('F','00','010',5,'E',-1,'00100')
    s='AR FL AR FL AR EL AR EL'.split()
    film('C','10011010','111X111000011',122,'C',-4,'10011111111X111111100',s)
    film('C','10010000','111X111000011',115,'E',-7,'00100111111X111111100',s)
    film('F','11010100','010',15,'E',-7,'00110011100')
    film('C','10011011000000','1100110011',62,'E',-10,'000001111111111111000011')
    print('7 framed leaves incl. 2 unbounded unary films with 8 proven crossings each')
def run_to(q,L,R,z,Z,cap):
    a=sparse(L,R);h=0;want=sparse('',Z)
    for t in range(cap+1):
        if q==z and {i-h for i in a}==want:return t
        q,h=sw(q,h,a)
    raise AssertionError((q,h,len(R)))
def samples():
    for k in range(1,8):
        N=k+4
        assert run_to('C','1001'+'1010'*k,'1100'*(N+1)+'1','E',
                      raw([1]+[2]*(k-1)+[8,1]+[2]*(N-1)+[1]),8*k+21)==8*k+21
    for u in range(2,13):
        run_to('E','',raw([2*u,0,0,1]),'E',raw([11,0]+[2]*u+[1]),4000)
    for b in range(1,13):
        run_to('E','',raw([2*b+1,0,1,0,1]),'E',raw([13,0]+[2]*b+[1]),5000)
    print('30 concrete short and terminal returns agree with the general derivations')
def residues():
    R=[]
    for x in range(4):
        a,r=x//2,x%2
        kp=(1-a)%2;seed=5+r;B4=2+(seed+kp)%2
        R.append((B4-2*kp-1)%4)
    assert R==[3,0,2,1]
    print('m modulo 4 on successive programs: 0→3→1→0; standard orbit stays at 2')
if __name__=='__main__':check_blank();check_films();samples();residues()
