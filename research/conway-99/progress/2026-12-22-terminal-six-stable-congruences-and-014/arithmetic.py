#!/usr/bin/env python3
"""Independent 21-coordinate shell integrality identities, no floating operations."""
import sys, hashlib, json
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import isqrt
source, fn=map(Path,sys.argv[1:])
raw=source.read_bytes(); sb=fn.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35"
assert hashlib.sha256(sb).hexdigest()=="3ec37db31811d2f431559c12cfeafd59815c5f23ce4ef1f4f894b07fc790130b"
S=json.loads(sb)
raw=raw.decode();exec(raw[raw.index('class Vec'):raw.index('iqu=')])
O=V['_o']
def shell(k):
    if k=='one': return O
    c=(k[0]=='C'); a=int(k[1]); t=int(k[2:])
    return F(1,2 if a==0 and t!=0 else 1)*get(c,a,t)
def only_equalities(target,eq):
    z=[list(row) for row in eq];p=0
    for j in range(len(target)):
        r=next((i for i in range(p,len(z)) if z[i][j]),None)
        if r is None:continue
        z[p],z[r]=z[r],z[p];s=z[p][j];z[p]=[x/s for x in z[p]]
        s=target[j];target=[x-s*y for x,y in zip(target,z[p])]
        for i in range(p+1,len(z)):
            s=z[i][j]
            if s:z[i]=[x-s*y for x,y in zip(z[i],z[p])]
        p+=1
    assert not any(target)
base=[V[k]for k in ('U018','U024','U026','U121','U228','U230')]+[get(1,1,23)-99*O]
packages=[[["G000",3],["C000",3],["G016",-2],["G020",1],["G022",1],["G028",1],["G030",2],["G032",-1],["G034",-1],["G036",2],["G123",-1],["C123",1],["G129",-1],["G131",-3],["G135",-3],["G139",-1],["G141",-1],["G222",4],["G226",1],["G232",2],["G234",-1],["G236",-1],["G238",-2],["G240",-3],["G242",2],["G333",1],["G335",4],["G339",7],["G341",-1],["G343",1],["G345",1],["G349",1],["G444",6],["G446",-4],["G448",-4],["G454",1],["G456",-2],["G458",2],["one",4]],[["G000",1],["C000",1],["G014",2],["C014",2],["G016",-1],["G022",2],["C028",-1],["G030",1],["G032",2],["G034",1],["G036",-1],["C042",5],["G123",1],["C123",4],["G125",-2],["G127",1],["G129",2],["G131",1],["G133",1],["G135",-2],["C137",2],["G139",1],["G222",-3],["G226",3],["G232",4],["G234",-2],["G236",2],["G240",-1],["G242",2],["G333",-1],["G337",2],["C339",-1],["G343",2],["G345",-1],["G347",-2],["C353",5],["G444",1],["G446",-4],["G450",-1],["G452",-4],["G454",3],["G458",-1],["one",1]]]
target=[F(1,2)*(V['G337']+V['G123']-O),
        F(1,6)*(V['G123']-3*O-3*V['G337']-2*get(1,1,37))]
for i,(parts,tar) in enumerate(zip(packages,target)):
    assert len(parts)==len(set(k for k,_ in parts))
    assert all(type(w) is int for _,w in parts)
    ans=sum((w*shell(k) for k,w in parts),0*O)
    only_equalities(tar-ans,base+([get(1,2,22)] if i else []))
    print('identity',i, len(parts),'integer shell terms, 21 exact coordinates: PASS')
