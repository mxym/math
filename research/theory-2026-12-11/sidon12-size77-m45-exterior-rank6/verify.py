#!/usr/bin/env python3
"""Verify exact, finite certificates for an m45/rank-four exterior with nontrivial radical."""
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json, sys
assert __debug__
def rows(profile):
    typ='R'
    S=16 if typ=='E' else 32; N=2048//S
    sg=lambda a,b:1-2*((a&b).bit_count()%2)
    q=lambda z: ( ((z>>0)&1)*((z>>1)&1)+((z>>2)&1)*((z>>3)&1)+(0 if typ!='E' else ((z>>2)&1)+((z>>3)&1)) + ((z>>4)&1))%2
    K=[sum(sg(i,z)*(-1)**q(z) for z in range(S))//(S//4) for i in range(S)]
    assert K[0]==(-1 if typ=='E' else 0) and set(K)==({-1,1} if typ=='E' else {-1,0,1})
    WA={0:(-11,-7,-3,1,5,9,13),4:(-7,-3,1,5,9),8:(-3,1,5),12:(1,)}
    C=[(z,b,w) for z in range(S) for b in ([0,8] if not q(z) else [4,12]) for w in WA[b]]
    L=len(C)
    AA=[];BB=[];UU=[];VV=[]
    def eq(v,b):
     AA.append(v);BB.append(b)
    def ubw(v,b):
     UU.append(v);VV.append(b)
    for z in range(S):
     freq=[int(t==z) for t,b,w in C]+[0]*(5*S)
     eq(freq,N-(z==0))
     v=[b*b if t==z else 0 for t,b,w in C]+[0]*(5*S)
     v[L+4*S:L+5*S]=[-2*N*sg(x,z) for x in range(S)]
     eq(v,N*32-1024*(z==0))
     for j in range(1,5):
      a=[w**j if t==z else 0 for t,b,w in C]+[0]*(5*S)
      if j==1:a[L:L+S]=[-N*sg(x,z) for x in range(S)]
      if j==2:a[L+S:L+2*S]=[-2*N*sg(x,z) for x in range(S)]
      if j==3:a[L:L+S]=[-133*N*sg(x,z) for x in range(S)];a[L+2*S:L+3*S]=[-6*N*sg(x,z) for x in range(S)]
      if j==4:a[L+S:L+2*S]=[-524*N*sg(x,z) for x in range(S)];a[L+3*S:L+4*S]=[-24*N*sg(x,z) for x in range(S)]
      eq(a,(45*N if j==2 else 5985*N if j==4 else 0)-(45**j if z==0 else 0))
    for x in range(S):
     a=[0]*(L+5*S);a[L+S+x]=a[L+4*S+x]=1;ubw(a,1)
     a=[0]*(L+4*S)+[K[x^y]+6*(x==y) for y in range(S)];v=20-24*(x==0)-4*K[x]
     if x==0:eq(a,v)
     else:ubw(a,v)
    c=[(-1 if q(z) else 1)*int(w%8==1) for z,b,w in C]+[0]*(5*S)
    ubw(c,1088-N*sum(q(z) for z in range(S)));ubw([-x for x in c],N*sum(q(z) for z in range(S))-960)
    for x in range(1,S):
     c=[sg(x,z)*w*w*b*b for z,b,w in C]+[0]*(5*S)
     const=45**2*32**2
     ubw(c,2048*1440-const);ubw([-a for a in c],const-2048*832)
    eq([w*w*b*b for z,b,w in C]+[0]*(5*S),2048*45*32-45**2*32**2)
    for x in range(S):
     c=[sg(x,z)*w*b*b for z,b,w in C]+[0]*(5*S)
     principal=45*32**2
     ubw(c,2048*32-principal)
     d=[-t for t in c];d[L+x]=2048*32
     ubw(d,principal)
    limits=[(0,None)]*L+[(0,1)]*S+[(0,0)]+[(0,1)]*(S-1)+[(0,None)]*S+[(0,0)]+[(0,None)]*(S-1)+[(0,0)]+[(0,1)]*(S-1)
    if profile is not None:
        h,s=profile
        for z in range(S):
            c=[int(t==z and w%8==1) for t,b,w in C]+[0]*(5*S)
            eq(c,40 if h==0 else (48 if (sg(h,z)<0)==s else 32))
    M={}
    for i,(v,b) in enumerate(zip(AA,BB)):
        M['e+'+str(i)]=(v,b)
        M['e-'+str(i)]=([-t for t in v],-b)
    for i,(v,b) in enumerate(zip(UU,VV)): M['u'+str(i)]=(v,b)
    for j,lim in enumerate(limits):
        if lim[1] is not None:
            v=[0]*(L+5*S);v[j]=1;M['v'+str(j)]=(v,lim[1])
    binary={i for i in list(range(L,L+2*S))+list(range(L+4*S,L+5*S)) if limits[i]==(0,1)}
    f=[int(a%8==1) for z,b,a in C]+[0]*(5*S)
    return M,f,binary,K

def combine(M,cert,len_f,goal=None):
    co=[0]*len_f
    rhs=0
    for n,g in cert:
        assert type(g) is int and g>0
        v,b=M[n]
        for j,x in enumerate(v):
            co[j]+=x*g
        rhs+=b*g
    assert all(x>=y for x,y in zip(co,goal or [0]*len_f))
    return rhs

def paths(tree, binary, path=None):
    path=[] if path is None else path
    if tree==0:
        yield path
    else:
        assert isinstance(tree,list) and len(tree)==3
        i,t0,t1=tree
        assert i in binary and all(j!=i for j,_ in path)
        yield from paths(t0,binary,path+[[i,0]])
        yield from paths(t1,binary,path+[[i,1]])

def affine_orbits(K):
    def table(a):
        return [a[0]*(x&1)^a[1]*((x>>1)&1)^a[2]*((x>>2)&1)^a[3]*((x>>3)&1)
                for x in range(16)]
    good=[]
    for a in permutations(range(1,16),4):
        u=table(a)
        if len(set(u))!=16: continue
        for y in range(16):
            if all(K[16+x]==K[16+(u[x]^y)] for x in range(16)):
                good.append((u,y))
    assert len(good)==720
    for x in (16,19):
        assert {16+(a[x^16]^b) for a,b in good}=={j for j,k in enumerate(K) if k==K[x]}
    return len(good)

def verify(read):
    C=json.loads(read('base-certificates.json'))
    M,f,binary,K=rows(None)
    assert affine_orbits(K)==720
    assert set(C)=={'max','min','dense'}
    for name,sgn,tgt in (('max',1,Fraction(7248,5)),('min',-1,-Fraction(129344,105))):
        scale,z=C[name]
        assert type(scale) is int and scale>0
        rhs=combine(M,z,len(f),[sgn*scale*x for x in f])
        assert Fraction(rhs,scale)==tgt
    M,f,binary,K=rows((0,0))
    assert combine(M,C['dense'],len(f))==-1298472960
    T=json.loads(read('binary-trees.json'))
    assert set(T)=={'19,0','19,1','16,0','16,1'}
    d={}
    for name in read('leaves-index.txt').splitlines():
        for txt in read(name).splitlines():
            h,s,j,path,g,ss=json.loads(txt)
            key=(h,s,j)
            assert key not in d
            d[key]=(path,g,ss)
    gaps=[]
    for k,t in T.items():
        h,s=map(int,k.split(','))
        M,f,binary,K=rows((h,s))
        n=0
        for i,p in enumerate(paths(t,binary)):
            pp,expected,g=d.pop((h,s,i))
            assert p==pp and expected>0
            N=M.copy()
            for j,val in p:
                v=[0]*len(f);v[j]=1
                N[f'b+{j}']=(v,val)
                N[f'b-{j}']=([-x for x in v],-val)
            assert combine(N,g,len(f))==-expected
            gaps.append(expected)
            n+=1
        print(h,s,'exact binary leaves',n)
    assert not d and len(gaps)==66
    print('weight(q_A) in [129344/105,7248/5]; uniform all40 profile strictly impossible')
    print('All 66 rank-four sign-profile leaves verified; smallest positive gap',min(gaps))

if __name__=='__main__':
    base=Path(__file__).resolve().parent
    verify(lambda name:(base/name).read_text())
