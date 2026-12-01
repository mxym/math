"""Native verifier for the W3 one-diagonal halter. Run python3 verify.py."""
from pathlib import Path
from itertools import product
import sys

M = Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("machine.txt")).read_text().strip().split("_")
assert len(M)==8 and all(len(r)==6 for r in M)
def sw(q): return {"A":"C","C":"A"}.get(q,q)
L = {(sw(q), b): (int(r[i]), 1 if r[i+1]=="R" else -1, sw(r[i+2]))
     for q,r in zip("ABCDEFGH",M) for b,i in enumerate((0,3))}
assert L["C",1] == (1,1,"Z")
P, S = "1100", "1001"
def put(w, h=0): return {h+i for i,v in enumerate(w) if v=="1"}
def run(a,q,h,n,frame=None):
    for _ in range(n):
        assert q!="Z"
        if frame is not None: assert frame[0] <= h <= frame[1]
        w,d,q=L[q,int(h in a)]
        (a.add if w else a.discard)(h)
        h+=d
    return q,h

def raw(w,v,n,j):
    a=put(w,1)
    assert run(a,"E",0,n)==("E",j),(w[:50],v[:50],n,j)
    assert a==put(v,j+1),(w[:50],v[:50],n,j)

films=[
 ("E",1,"001",6,"A",3,"111"),
 ("A",1,"1000",6,"F",-1,"1100"),
 ("A",1,"1001",6,"E",-1,"1100"),
 ("F",0,"0111",4,"A",4,"1001"),
 ("F",3,"101010",10,"F",-1,"101100"),
 ("F",2,"00010",7,"E",1,"00100"),
 ("F",3,"010011000",11,"F",0,"010100100"),
 ("F",5,"10111010",12,"F",-1,"10111100"),
 ("F",2,"01010",8,"E",0,"01100"),
 ("F",3,"011010",9,"E",0,"011100"),
 ("F",4,"1010110",12,"F",0,"1011001"),
 ("F",4,"101010",10,"F",0,"101100"),
 ("F",2,"0010",8,"E",0,"0100"),
 ("F",2,"00110",10,"E",0,"01001"),
 ("F",2,"011101",8,"Z",6,"100111"),
]
for q,h,w,t,z,H,v in films:
    a=put(w)
    assert run(a,q,h,t,(0,len(w)-1))==(z,H),(w,t)
    assert a==put(v),(w,v,a)

a=set()
assert run(a,sw("A"),0,1330)==("E",-50)
assert a==put("1"*46+"0"*6+P+S,-49)

total=0
for j,bm,g,T in product(range(8),range(1,7),(2,4),("00","10110010","00101101")):
    b=j+bm
    w=2*b+10-2*j-g
    t=(8*j+28)*b-4*j*j+12*j+116
    if g==4: t+=8*b+28-8*j
    raw("1"*(2*b+1)+"0"*(2*j+4)+"1"+"0"*g+"11"+T,
        "100"+P*j+"1"+P*((g-2)//2)+"1"*w+"00"+T,t,-4)
    total+=1
for j,pad in product(range(1,9),range(1,8)):
    b=j+pad
    p=2*b+1
    raw("1"*p+"0"*(2*j+4)+S,"1100"+P*(j-1)+"111100"+P*(b+2-j)+S,
        p*p+38*p+196-40*j,-3)
    total+=1
for b in range(1,30):
    raw("1"*(2*b+1)+"0"*4+"10000"+S,"11100111100"+P*(b+2)+S,
        4*b*b+100*b+315,-3)
    total+=1
for j,d in product(range(9),range(1,10)):
    p=2*j+2*d
    a=put("1"*p+"0"*(2*j+4)+S,1)
    assert run(a,"E",0,p*p+38*p+199-50*j)[0]=="Z"
    assert len(a)==p+9
    total+=1
print(f"PASS: {len(films)} finite films, exact cold checkpoint, {total} warm/stop parameter checks.")
