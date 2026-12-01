#!/usr/bin/env python3
"""Exact finite windows and finite no-go for the partial BB(8) controller."""
from itertools import product
from pathlib import Path

HERE = Path(__file__).parent
PRINTED = (HERE / "partial-machine.txt").read_text().strip()
assert PRINTED == "1RD1RA_1RA0LA_1LB1LC_0RE1RF_0LC0LE_???0RG_1RZ0LE_??????"
SWAP = str.maketrans("AC", "CA")
S = "ABCDEFGH"
def unpack(s):
    rows = s.split("_")
    assert len(rows) == 8 and all(len(x) == 6 for x in rows)
    return {(q, b): row[3*b:3*b+3] for q,row in zip(S, rows) for b in (0,1)}
table = {(q.translate(SWAP),b): act.translate(SWAP) for (q,b),act in unpack(PRINTED).items()}
assert ["".join(table[q,b] for b in (0,1)) for q in S] == [
    "1LB1LA","1RC0LC","1RD1RC","0RE1RF","0LA0LE","???0RG","1RZ0LE","??????"]
assert {k for k,v in table.items() if v == "???"} == {("F",0),("H",0),("H",1)}

def bits(w):
    return sum((c == '1') << j for j,c in enumerate(w))
def film(q,h,w,n,goal,standard=False):
    a = bits(w)
    visited = []
    tab = unpack(PRINTED) if standard else table
    for _ in range(n):
        assert 0 <= h < len(w), (q,h,w,visited)
        b = a >> h & 1
        act = tab[q,b]
        assert act != "???", (q,b)
        visited.append(q+str(b))
        a = (a & ~(1 << h)) | (int(act[0]) << h)
        h += 1 if act[1]=='R' else -1
        q=act[2]
    Q,H,W = goal
    assert (q,h,a) == (Q,H,bits(W)), ((q,h,a),goal,visited)
    return tuple(visited)

assert film('A',0,'000',3,('C',1,'100'),True) == ('A0','D0','E0')
for r in (0,1,2,3,7,24,51):
    for y in (0,1):
        w='00'+'1'*r+'00'+str(y)
        z='11'+'1'*r+'100'
        expected=('A0','B0')+('C1',)*(r+1)+('C0','D0')+ (('E0',) if y==0 else ('E1','E0'))
        assert film('A',1,w,len(expected),('A',r+3-y,z)) == expected
assert film('A',2,'010',6,('A',0,'100'))==('A0','B1','C0','D0','E1','E0')
assert film('A',2,'11011',8,('A',2,'11100'))==('A0','B1','C1','C0','D1','F1','G1','E0')
assert film('A',2,'11010',7,('Z',5,'11101'))==('A0','B1','C1','C0','D1','F1','G0')
for k in (2,3,4,8,17):
    w='0'+'1'*k+'000'
    z='0'+'1'*(k+1)+'00'
    assert film('A',k+1,w,5,('F',k+2,z))==('A0','B1','C1','C0','D1')
print("PASS: real standard-A blank entry (3); local normal (8), explicit Z (7), unit (6);")
print("      sample replays of the all-r ordinary formula and of the remaining F0 entrance")

def code(act):
    if act == '???': return None
    if act[2]=='Z': return (int(act[0]),1 if act[1]=='R' else -1,8)
    return (int(act[0]),1 if act[1]=='R' else -1,S.index(act[2]))
T = [code(table[q,b]) for q in S for b in (0,1)]
options = tuple(product((0,1),(-1,1),range(8)))
assert len(options)==32
def reaches(width, init, target, h0):
    q,h,a=5,h0,init
    seen=set()
    while True:
        if q==0 and h==h0 and a==target: return True
        if q==8 or not 0<=h<width: return False
        st=(q,h,a)
        if st in seen: return False
        seen.add(st)
        b=a>>h & 1
        v,d,q=T[2*q+b]
        a=(a&~(1<<h)) | (v<<h)
        h+=d

for p in (0,1,2):
    w='0'*p+'011100'+'0'*p; z='0'*p+'100100'+'0'*p
    i,t=bits(w),bits(z)
    n=0; hits=0
    for f,u,v in product(options, repeat=3):
        T[10],T[14],T[15]=f,u,v
        n+=1; hits+=reaches(len(w),i,t,4+p)
    assert n==32768 and hits==0
    print(f"PASS: scratch zeros per side={p}, {n} complete continuing assignments, {hits} hits; no tick cutoff")
