"""Integer response-book certificate for the unlogged Shannon capacity of C7. Python 3.9+."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import prod
from pathlib import Path
import hashlib, importlib.util, json, sys, tempfile

import verify_shannon_c7_two_level as old
from verify_shannon_c7_isolated_tang import require

HERE=Path(__file__).resolve().parent
CERT="shannon_c7_parity_sidebooks.json"
ABC="BNADOHV"
ROLES=["B","X0","XV","XH","R","PH","PV"]
ADJ=set("BO BH BV NA ND NO NH NV AD AH DV".split())
# (rotated input, reference) in each of three segments. All elementary powers are powers of Y.
PLANS={"3":[("G5","G5")]*3,"4":[("G5","G5"),("G10D","G10"),("G5","G5")],
       "5":[("G5","G5"),("G10D","G10"),("G10D","G10")],
       "6":[("sG10","G10"),("G10D","G10"),("G10D","G10")],
       "9":[("G15h","G15X"),("G15Dh","G15X"),("G15Dh","G15X")],
       "9m":[("G15h","G15X"),("G15Dh","G15Ah"),("G15Dh","G15Ah")]}
# Coded side replacement at each node: outer, its inner sibling, the original 15D pattern.
# "-" keeps the old H and V sides, respectively; "H" explicitly selects the old H side.
ASSIGN={"g0":[("6","6"),("5","5"),("3","3")],
        "g1":[("5","5"),("4","4"),("3","3")],
        "g3":[("9","9"),("6","6"),("3","-")],
        "g5":[("-","H")],
        "g7":[("9m","9m"),("-","-"),("3","3")]}

def sigma(row):
    return (*row[:4],row[5],row[4])

def het(L,R,N,SH,SV):
    a,t,s,o,h,v=R; A,T,S,O,H,V=L
    j,no,nh,nv=N; jh,qh=SH; jv,qv=SV
    return ((A-T)*(a-t)+T*s+S*t,T*o+O*t,
            j*o+jh*h+jv*v,no*o+qh*h+qv*v,
            nh*o+(jv-qv)*v,nv*o+(jh-qh)*h)

def sep(w,z):
    return any(a+b in ADJ or b+a in ADJ for a,b in zip(w,z))
def wt(ws,rows):
    return sum(prod(v[ABC.index(a)] for v,a in zip(rows,w)) for w in ws)

def verify(c,first,second,full=False):
    S=first["S3b"];code=S["B"]+S["H"]
    require(len(code)==21 and all(sep(u,v) for u,v in combinations(code,2)), "21 separated side-box words")
    stats=c["spectra"];books={}
    for typ,plan in PLANS.items():
        rows=[stats[n+":"+q] for n,q in plan]
        require(all(len(row)==7 and all(len(v)==4 and v[0]>=v[1]>=v[2]>=abs(v[3]) and (v[2]-v[3])%2==0 for v in row) for row in rows),"response ranges")
        vals=[wt(code,[[v[k] for v in row] for row in rows]) for k in range(4)]
        j,z,s,t=vals
        require((s-t)%2==0,"parity count")
        books[typ]=(j,j-z+(s-t)//2)
        require(list(books[typ])==list(map(int,c["books"][typ])),"book "+typ)
    P=c["patterns"];base=second["base_profile"]
    prof={"G5":base,"G10":P["P10"][0],"sG15AX":sigma(P["P15A8"][0]),
          "sG15Ah":sigma(list(P["P15A8"][0][:2])+list(P["P15A8"][1]))}
    def pattern(n,g,depth):
        L,J0,h,v=P[n]
        if n.startswith("N<"):
            nested,rc=n[2:-1].rsplit(">,",1); nested+=">"
        elif n.startswith("S<"):
            _,rc,nested=n[2:-1].split(",")
        else:
            nested=None
        if nested:
            a,b,d,e=pattern(nested,g,depth+1)
            J0=het(a,prof[rc],b,d,e)[2:]
        x,y=ASSIGN[g][depth]
        def take(k,default):
            if k=="-":return default
            if k=="H":return h
            return books[k]
        return L,J0,take(x,h),take(y,v)
    Z={"G5":base}
    for st in c["tree"]:
        g=st["name"]
        if g=="g0":
            # Reassociate the first 35-coordinate branch along a pure Gao spine.
            L,N=P["P15X"][:2]
            for w in ("3","4","5"):
                inherited=het(L,base,N,books[w],books[w])[2:]
                own=(L[2],L[2]-L[3])
                L=het(L,base,L[2:],own,own);N=inherited
            Z[g]=het(L,sigma(base),N,books["6"],books["6"])
        elif st["op"]=="sigma":Z[g]=sigma(Z[st["of"]])
        else:
            require(st["op"]=="hetgao","gadget type")
            a,b,d,e=pattern(st["pattern"],g,0);Z[g]=het(a,Z[st["R"]],b,d,e)
    V=[]
    for g in ("g0","g4","g8"):
        a,t,s,o,h,v=Z[g];V.append([a-t,o,v,h,t,t,t])
    require(V==[[int(n) for n in row] for row in c["child_rows"]],"resulting inputs")
    W=[wt(S[l],V) for l in ABC]
    require(V[1][5]==V[1][6],"rule mutation preserves the profile")
    plain=wt(first["K4a"],[W]*4)
    j=wt(["AHN","DVN"],V);W[0]-=j;W[1]-=j
    R=wt(first["K4a"],[W]*4)
    require((j,R)==(int(c["j"]),int(c["R4"])),"outer selection")
    if full:
        from math import comb
        N=sum(comb(4,t)*j**(4-t)*wt(ws,[W]*t) for t,ws in enumerate(first["residual_codes"]))
        require(plain==int(c["basic_M680"]) and N==int(c["N680"]) and N>plain>int(first["tang_M680"]),"finite code and original Tang integer")
        lo,hi=[Fraction(c[key]) for key in ("finite_lower","finite_upper")]
        require(N*lo.denominator**680>lo.numerator**680 and N*hi.denominator**680<hi.numerator**680,"680th-root enclosure")
        print("PASS: finite 680-coordinate code; rate in ("+str(c["finite_lower"])+", "+str(c["finite_upper"])+")")
        return
    def sign(x):
        a,b=Fraction(x).as_integer_ratio();D=a**5-2*b**5;H=D**34-j*b**170
        require(D>0 and H>0,"radicals")
        return R*b**680-H**4
    require(sign(c["lower"])>0>sign(c["upper_for_this_rate"]),"strict rate enclosure")
    print("PASS: six new sidebooks, nested seven-family construction; rate in ("+c["lower"]+", "+c["upper_for_this_rate"]+")")

def physical(CT,M,c,first,second,root):
    base,T,ex,_=CT.load_base();BG,_,_=CT.build(base,T,ex,verbose=False);g=base
    one=lambda a:[(a,)]
    G5={key:one(getattr(g,key)) for key in ("B","R","PH","PV","X0","XH","XV")}
    def sg(v):
        return {k:v[{"PH":"PV","PV":"PH","XH":"XV","XV":"XH"}.get(k,k)] for k in v}
    named={"G5":G5,"sG5":sg(G5)}
    for nm,a,b in [("G10","G5","G5"),("G10A","sG5","G5"),("G10D","G5","sG5"),("G15X","G10","G5"),("G15AX","G10A","G5")]:
        named[nm]=M.gao_sets(named[a],named[b])
    named["sG10"]=sg(named["G10"])
    named["G15h"]={**named["G15X"],"X0":BG["X15_0"],"XH":BG["X15_H"],"XV":BG["X15_V"]}
    # The first two disjoint blocks in X15A_r form its H-part, the last two its V-part.
    named["G15Ah"]={**named["G15AX"],"X0":BG["X15A_0"],"XH":BG["X15A_r"][:2],"XV":BG["X15A_r"][2:]}
    named["G15Dh"]=sg(named["G15Ah"])
    @lru_cache(None)
    def F(i):
        a,b,d,e,f=g.ring.decode(i)
        return sum((x%7)*7**j for j,x in enumerate((a,2-d,f,b,2-e)))
    require({F(x) for x in second["isolated_base"]}==set(second["isolated_base"]),"F preserves external selector")
    @lru_cache(None)
    def fused(a,b):return CT.prod2(g.ring,a,b,"fused")
    @lru_cache(None)
    def fr(a):return a.apply(F)
    def fmt(rows,k,transform):
        Z=[]
        for row in rows:
            if k>=2 and len(row)>=2 and row[0].width==row[1].width==1:
                row=(fused(row[0],row[1]),)+row[2:]
            Z.append(tuple(fr(x) for x in row) if transform else row)
        return Z
    for key,want in c["spectra"].items():
        n,q=key.split(":");src=named[n];ref=named[q];k=sum(a.width for a in src["B"][0])
        even=fmt(ref["X0"],k,False);odd=fmt(ref["XH"]+ref["XV"],k,False);row=[]
        for role in ROLES:
            A=fmt(src[role],k,True);j=CT.size(A)
            u=CT.count_outside(A,even);v=CT.count_outside(A,odd);h=CT.count_outside(A,even+odd)
            row.append([j,j-h,u+v-2*h,v-u])
        require(row==want,"set-level response "+key)
    y=CT.compute_all(verbose=False)
    require(list(y["base_profile"])==second["base_profile"] and all(y["base_axioms"].values()),"reduced-base profile and axioms")
    led=json.loads((root/"vendor_tan/data/certificates.json").read_text());led["base_gadget"]["profile"]=list(y["base_profile"])
    for k,v in second["five_overlap_counts"].items():
        require(v==y[k],"original reduced overlap "+k);led["certificates"][k]["value"]=v
    p=M.tan_patterns(led,M.C.theorem2(led));t2=M.C.theorem2(led)
    tree=json.loads((root/"certificate.json").read_text())["gadgets"]
    require(tree==c["tree"],"original expression tree")
    for n,stored in c["patterns"].items():
        if n not in p:M.chain_pattern(led,t2,p,n)
        L,kw,_=p[n];a,b,d=kw["J0"],kw["JH"],kw["JV"]
        actual=[list(L.as_tuple()),[a.j0,a.o0,a.h0,a.v0],[b.j,b.q],[d.j,d.q]]
        require(actual==stored,"original reduced pattern "+n)
    print("PASS: all set-level response vectors, reduced inputs and inherited patterns from pinned base files")

def main():
    if sys.flags.optimize:raise SystemExit("Run without -O.")
    ap=argparse.ArgumentParser();ap.add_argument("--upstream")
    ap.add_argument("--unpeeled",action="store_true",help="recount the full-base finite construction instead of the two-level construction")
    args=ap.parse_args()
    first=json.loads((HERE/old.FIRST).read_text());second=json.loads((HERE/old.NEW).read_text());c=json.loads((HERE/CERT).read_text())
    full=c["full_base_instance"]
    original={"base_profile":[367,8,367,322,26,19],"isolated_base":[],
              "five_overlap_counts":full["five_overlap_counts"]}
    if args.upstream:
        root=Path(args.upstream).resolve()
        for n,h in first["upstream_files_sha256"].items():
            require(hashlib.sha256((root/n).read_bytes()).hexdigest()==h,"upstream hash: "+n)
        raw=json.loads((root/"vendor_tan/data/base_c7.json").read_text())
        if not args.unpeeled:raw=old.reduced_base(raw,second)
        spec=importlib.util.spec_from_file_location("_tang_response_books",root/"check_c9.py")
        M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
        from shannon import certificates as CT
        from shannon_c7_compact_count import install
        install();original_loader=CT.load_base
        with tempfile.TemporaryDirectory() as tmp:
            loc=Path(tmp)/"reduced.json";loc.write_text(json.dumps(raw))
            @lru_cache(None)
            def reduced(p=None):return original_loader(loc if p is None else p)
            CT.load_base=reduced
            try:physical(CT,M,full if args.unpeeled else c,first,original if args.unpeeled else second,root)
            finally:CT.load_base=original_loader
    old.verify(second,first)  # the common two-box rule and terminal
    verify(c,first,second)
    verify(full,first,original,full=True)
if __name__=="__main__":main()
