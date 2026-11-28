"""Replicate the two selector levels; the optional full replay requires Tang's pinned checkout."""
import argparse
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import tempfile

from verify_shannon_c7_isolated_tang import require, CERT as FIRST

HERE=Path(__file__).resolve().parent
NEW="shannon_c7_two_level_selector.json"
LETTERS="BNADOHV"

def dig(n):
    return tuple(n//7**i%7 for i in range(5))

def tmap(n):
    a,b,c,d,e=dig(n)
    return sum((v%7)*7**i for i,v in enumerate((2-b,d,a,2-c,e)))

def separated5(x,y):
    return any((a-b)%7 not in (6,0,1) for a,b in zip(dig(x),dig(y)))

def reduced_base(raw, nc):
    E=set(nc["isolated_base"])
    require(E=={700,11554} and E<=set(raw["I0"])&set(raw["X"]), "two common base words")
    require(all(tmap(x)==x for x in E), "base words fixed pointwise")
    require(all(separated5(a,b) for a,b in combinations(E,2)), "isolated pair")
    raw=dict(raw)
    for key in ("I0","X"):
        raw[key]=[a for a in raw[key] if a not in E]
    used=raw["I0"]+raw["X"]+raw["PH"]+raw["PV"]
    used += [i for pair in raw["exchanges"]["pairs"] for point in pair for i in point]
    require(all(separated5(e,x) for e in E for x in used), "all retained and exchange supports separated")
    return raw

def verify(nc, first):
    S={l:list(ws) for l,ws in first["S3b"].items()}
    require(S["N"].count("DHN")==1 and "DVN" not in S["N"], "one mutation")
    S["N"][S["N"].index("DHN")]="DVN"
    adj=set("BO BH BV NA ND NO NH NV AD AH DV".split())
    def sep(w,u):
        return any(a+b in adj or b+a in adj for a,b in zip(w,u))
    def code(ws,k):
        return len(ws)==len(set(ws)) and all(len(w)==k and set(w)<=set(LETTERS) for w in ws) and all(sep(w,u) for w,u in combinations(ws,2))
    require(set(S)==set(LETTERS) and all(code(ws,3) for ws in S.values()), "modified output lanes")
    for a,b in adj:
        require(all(sep(w,u) for w,u in product(S[a],S[b])), "modified separated pair "+a+b)
    J=nc["isolated_words"]
    require(J==["AHN","DVN"] and code(J,3) and all(z in S["B"] and z in S["N"] for z in J), "shared boxes")
    X={l:[z for z in ws if z not in J] for l,ws in S.items()}
    require(all(sep(t,z) for t in J for ws in X.values() for z in ws), "peeling is legal")
    V=[list(map(int,row)) for row in nc["child_rows"]]
    require(len(V)==3 and all(len(u)==7 and all(x>0 for x in u) for u in V), "child dimensions")
    require(V[1][5]==V[1][6], "H,V tie in second child")
    def wt(ws,rows):
        return sum(prod(v[LETTERS.index(a)] for a,v in zip(w,rows)) for w in ws)
    v=[wt(X[l],V) for l in LETTERS]
    j=wt(J,V)
    K=first["K4a"]
    require(code(K,4), "terminal independence")
    R=wt(K,[v]*4)
    require((j,R)==(int(nc["j"]),int(nc["R4"])) and v==list(map(int,nc["residual_weights"])), "two-level counts")
    def compare(s):
        a,b=Fraction(s).as_integer_ratio()
        D=a**5-2*b**5
        h=D**34-j*b**170
        require(D>0 and h>0,"positive radicals in rational test")
        return R*b**680-h**4
    require(compare(nc["lower"])>0>compare(nc["upper_for_this_rate"]),"strict decimal enclosure")
    return V

def rebuild(root,nc,first):
    root=Path(root).resolve()
    for name,h in first["upstream_files_sha256"].items():
        require(hashlib.sha256((root/name).read_bytes()).hexdigest()==h,"pinned upstream: "+name)
    def read(name):
        return json.loads((root/name).read_text())
    raw=reduced_base(read("vendor_tan/data/base_c7.json"),nc)
    spec=importlib.util.spec_from_file_location("_fixed_tang_two_level",root/"check_c9.py")
    upstream=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(upstream)
    from shannon import certificates as CT
    from shannon_c7_compact_count import install
    from functools import lru_cache
    install()
    # Upstream calls load_base() repeatedly, including inside nested left patterns.
    # Redirect only the default base file; every caller gets the same reduced gadget.
    original=CT.load_base
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"reduced.json"
        path.write_text(json.dumps(raw))
        @lru_cache(None)
        def modified(p=None):
            return original(path if p is None else p)
        CT.load_base=modified
        try:
            y=CT.compute_all(verbose=False)
            require(all(y["base_axioms"].values()),"modified base gadget axioms")
            require(list(y["base_profile"])==nc["base_profile"],"new base profile")
            led=read("vendor_tan/data/certificates.json")
            led["base_gadget"]["profile"]=list(y["base_profile"])
            require(set(nc["five_overlap_counts"])=={"C1","C2","C3","C4","q15"},"overlap fields")
            for k,v in nc["five_overlap_counts"].items():
                require(v==y[k],"recomputed overlap "+k)
                led["certificates"][k]["value"]=y[k]
            C=upstream.C
            t2=C.theorem2(led)
            pats=upstream.tan_patterns(led,t2)
            P={"G5":(C.base_profiles(led)[0],5)}
            for st in read("certificate.json")["gadgets"]:
                if st["op"]=="sigma":
                    g,d=P[st["of"]]
                    P[st["name"]]=(upstream.sigma(g),d)
                else:
                    require(st["op"]=="hetgao","only the pinned heterogeneous steps")
                    n=st["pattern"]
                    if n not in pats:
                        upstream.chain_pattern(led,t2,pats,n)
                    L,kw,dl=pats[n];g,dr=P[st["R"]]
                    P[st["name"]]=(upstream.hetgao(L,g,**kw),dl+dr)
            rows=[(list(upstream.Phi(P[n][0])),P[n][1]) for n in ("g0","g4","g8")]
        finally:
            CT.load_base=original
    require(rows==list(zip([[int(x) for x in v] for v in nc["child_rows"]],[35,75,60])),"all modified profiles")
    print("PASS: two base words, exchange supports, five base counts and all modified child profiles")

def main():
    if sys.flags.optimize:
        raise SystemExit("Run without -O: the upstream replay uses assertions.")
    p=argparse.ArgumentParser()
    p.add_argument("--upstream",help="path to Tang's pinned checkout; full recount with NumPy")
    args=p.parse_args()
    nc=json.loads((HERE/NEW).read_text())
    first=json.loads((HERE/FIRST).read_text())
    if args.upstream:
        rebuild(args.upstream,nc,first)
    verify(nc,first)
    print("PASS: two-level C7 construction rate in ("+nc["lower"]+", "+nc["upper_for_this_rate"]+")")
if __name__=="__main__":
    main()
