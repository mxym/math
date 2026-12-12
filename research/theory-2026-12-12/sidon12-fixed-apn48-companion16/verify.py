#!/usr/bin/env python3
"""Standard-library geometry and native exact replay for the fixed APN 48-section."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse
import ctypes
import hashlib
import json
import os
import re
import subprocess
import sys

D=Path(__file__).resolve().parent
FILES={
 "sheet-s.cpp":"737d23d3f701b356362a4495232850129ca40fcee60e779df55a03f439658418",
 "sheet-l.cpp":"f6e5f05b81adf5c124616fe9d5722481ab3b4d6c2993993aa9d19b04d2eaa7ca",
 "small-support.cpp":"1f6e18c07515357d7d1e7c0e2ed4b22b1714a7385cbfc13d1c807f96f3f6ca6b",
}

def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a&32:a^=37  # z^5+z^2+1
    return r

def pow2(a,n):
    for _ in range(n):a=mul(a,a)
    return a

def apn(i):
    x=i&31;y=i>>5
    t=x^pow2(x,1)^pow2(x,2)^pow2(x,3)^pow2(x,4)
    assert t in (0,1)
    return mul(mul(x,x),x)^(y*(pow2(x,4)^x))^(32*y*t)

def diff(C):
    return {a^b for a,b in combinations(C,2)}

def add(B,row):
    while row:
        j=row.bit_length()-1
        if j not in B:
            B[j]=row
            return
        row^=B[j]

def fixed():
    P=[i+(apn(i)<<6) for i in range(64)]
    A=[p for p in P if p<2048]
    C=[p^2048 for p in P if p>=2048]
    assert len(A)==48 and len(C)==16
    assert len(diff(P))==2016 and len(diff(A))==1128 and len(diff(C))==120
    assert not (diff(A)&diff(C))
    basis={}
    for a in A:add(basis,a^A[0])
    assert len(basis)==11
    R={ (x^C[0])&63 for x in C }
    assert len(R)==16 and {x^y for x in R for y in R}==R
    return A,C,R

def geometry(src):
    A,C,R=fixed()
    X=[x&63 for x in C];Y=[x>>6 for x in C]
    I={x:i for i,x in enumerate(X)}
    DA=diff(A)
    linear={}
    normals=[]
    for t in range(1,64):
        T={z for z in range(32) if t+(z<<6) not in DA}
        a=min(T)
        H={z^a for z in T}
        assert len(H)==(8 if t in R else 16)
        assert H=={x^y for x in H for y in H}
        ort=[v for v in range(1,32) if all((v&z).bit_count()%2==0 for z in H)]
        if t in R:
            assert len(ort)==3
            linear[t]=ort
        else:
            assert len(ort)==1
            normals.extend(ort)
    assert len(normals)==48 and Counter(Counter(normals).values())=={3:16}
    rows={}
    for i,j in combinations(range(16),2):
        for v in linear[X[i]^X[j]]:
            add(rows, (v<<(5*(i-1)) if i else 0)^(v<<(5*(j-1))))
    free=[i for i in range(75) if i not in rows]
    assert len(free)==5
    bases=[]
    for z in free:
        b=1<<z
        for j,r in sorted(rows.items()):
            if (r&b).bit_count()%2:b|=1<<j
        assert all((r&b).bit_count()%2==0 for r in rows.values())
        bases.append(b)
    def val(u,i):
        return ((u>>(5*(i-1)))&31) if i else 0
    ss=set();ll=set()
    for mask in range(32):
        p=0
        for i,b in enumerate(bases):
            if mask>>i&1:p^=b
        Z=tuple(Y[i]^Y[0]^val(p,i) for i in range(16))
        D0=[X[i]+(Z[i]<<6) for i in range(16)]
        dd=diff(D0)
        assert not (DA&dd)
        if len(dd)==120:
            ss.add(Z)
        else:
            assert len(dd)==15
            assert all(Z[I[x^y^X[0]]]==Z[I[x]]^Z[I[y]] for x in X for y in X)
            assert len({x^y^D0[0] for x in D0 for y in D0})==16
            ll.add(Z)
    known={tuple(Y[I[x^t]]^Y[I[X[0]^t]] for x in X) for t in R}
    assert ss==known and len(ss)==len(ll)==16
    roots=[[x+(z<<6) for x,z in zip(X,v)] for v in sorted(ll)]
    for f,code in src.items():
        t=code.decode()
        for name,vals in (("A",A),("C",C)):
            m=re.search(rf"const int {name}\[\d+\]=\{{([^}}]+)\}};",t)
            assert m and list(map(int,m.group(1).split(",")))==vals,(f,name)
        if f=="sheet-l.cpp":
            r=re.search(r"const int ROOTS\[16\]\[16\]=(\{\{[^;]+\}\});",t)
            assert r and json.loads(r.group(1).replace("{","[").replace("}","]"))==roots
    ack=Counter()
    for k in range(5,17):
        for S in combinations(range(16),k):
            T={}
            for i,j in combinations(range(k),2):
                for v in linear[X[S[i]]^X[S[j]]]:
                    add(T,(v<<(5*(i-1)) if i else 0)^(v<<(5*(j-1))))
            e=5*(k-1)-len(T)
            im={}
            for p in bases:
                x0=val(p,S[0]);r=0
                for i,j in enumerate(S[1:]):r|=(val(p,j)^x0)<<(5*i)
                add(im,r)
            assert len(im)==e,S
            ack[k]+=1
    assert sum(ack.values())==63019
    print("Geometry:",len(A),len(C),"literal pair control;",
          len(ss),len(ll),"sheets; all",sum(ack.values()),"size>=5 domains extend; fixed normal max 3.")
    return A,C

def native(raw,l,h,n):
    a=os.memfd_create("math-object")
    b=os.memfd_create("math-library")
    name=lambda i:f"/proc/self/fd/{i}"
    lib=lambda s:subprocess.check_output(["g++","-print-file-name="+s],text=True).strip()
    subprocess.run(["g++","-pipe","-fPIC","-O3","-mpopcnt","-x","c++","-std=c++17","-","-c","-o",name(a)],input=raw,pass_fds=(a,),check=True)
    subprocess.run(["ld","-shared",lib("crtbeginS.o"),name(a),lib("libstdc++.so"),lib("crtendS.o"),"-o",name(b)],pass_fds=(a,b),check=True)
    f=ctypes.CDLL(name(b)).run
    f.argtypes=(ctypes.c_int,ctypes.c_int,ctypes.c_int)
    f.restype=ctypes.c_int
    return f(l,h,n)

def receipts(out,kind,C):
    lines=out.splitlines()
    if kind=="s":
        scope=[]
        for line in lines:
            v=re.fullmatch(r"A48_S_SHEET_REPEAT_CARRIER_TERMINAL k=(\d+) elig=\d+ largest=\d+ nodes=\d+ zero",line)
            assert v,line
            scope.append(int(v.group(1)))
        assert scope==list(range(5,17))
    elif kind=="l":
        scope=[]
        for line in lines:
            v=re.fullmatch(r"A48_L_SHEET_REPEAT_CARRIER_TERMINAL root=(\d+) k=(\d+) scans=(\d+) elig=\d+ largest=\d+ nodes=\d+ zero",line)
            assert v,line
            s,k,n=map(int,v.groups())
            assert n=={5:2688,6:448}[k]
            scope.append((s,k))
        assert scope==[(s,k)for s in range(16)for k in (5,6)]
    elif kind=="small":
        scope=[]
        for line in lines:
            v=re.fullmatch(r"A48_SMALL_SUPPORT_TERMINAL k=(\d+) supports=(\d+) frames=\d+ good_frames=\d+ heads=\d+ enough=\d+ peak=\d+ nodes=\d+ zero",line)
            assert v,line
            k,n=map(int,v.groups())
            assert n=={2:15,3:105,4:455}[k]
            scope.append(k)
        assert scope==[2,3,4]
    else:
        assert lines==["TRUE_B19_SINGLE_SHEET_CARRIER k=16 mask=65535 "+','.join(map(str,C))+","]

def main():
    assert __debug__
    p=argparse.ArgumentParser()
    p.add_argument("--geometry-only",action="store_true")
    p.add_argument("--source",nargs=4,metavar=("FILE","LO","HI","TARGET"))
    q=p.parse_args()
    src={n:(D/n).read_bytes() for n in FILES}
    for n,s in src.items():assert hashlib.sha256(s).hexdigest()==FILES[n],n
    if q.source:
        fn,lo,hi,n=q.source
        raise SystemExit(native(src[fn],int(lo),int(hi),int(n)))
    _,C=geometry(src)
    if q.geometry_only:return
    for name,lo,hi,target,kind in (("sheet-s.cpp",5,16,17,"s"),("sheet-l.cpp",0,15,17,"l"),("small-support.cpp",2,4,17,"small"),("sheet-s.cpp",16,16,16,"positive")):
        args=[sys.executable,"-B","-S",__file__,"--source",name,str(lo),str(hi),str(target)]
        t=subprocess.run(args,check=True,stdout=subprocess.PIPE,text=True)
        receipts(t.stdout,kind,C)
        print(t.stdout,end="")
    print("Fixed source: exact opposite-half companion size 16, not a global bound.")

if __name__=="__main__":
    main()
