"""Exact verification of isolated-box bounds for the seven-cycle. Python >= 3.9."""
import argparse
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import hashlib
import json
import sys

CERT = "shannon_c7_isolated_tang_certificate.json"

def require(test, message):
    if not test:
        raise ValueError(message)

def verify(c):
    alphabet = "BNADOHV"
    require(c["labels"] == alphabet, "label order")
    sep = set("BO BH BV NA ND NO NH NV AD AH DV".split())
    require(sep == set(c["separated"]), "separation graph")
    def separated(w, u):
        return any(a+b in sep or b+a in sep for a,b in zip(w,u))
    def checkcode(ws, n):
        require(len(set(ws)) == len(ws) and all(len(w)==n and set(w)<=set(alphabet) for w in ws), "word list")
        require(all(separated(w,u) for w,u in combinations(ws,2)), "terminal/lane separation")
    def weight(ws, rows):
        return sum(prod(v[alphabet.index(a)] for v,a in zip(rows,w)) for w in ws)
    S, K = c["S3b"], c["K4a"]
    require(set(S)==set(alphabet), "rule labels")
    for words in S.values():
        checkcode(words,3)
    for a,b in sep:
        require(all(separated(w,u) for w,u in product(S[a],S[b])), "cross-lane separation")
    checkcode(K,4)
    inp = c["children"]
    require([(x["field"],x["dimension"]) for x in inp]==[("Phi(g0)",35),("Phi(g4)",75),("Phi(g8)",60)], "upstream fields")
    A=[list(map(int,x["weights"])) for x in inp]
    require(all(len(x)==7 and min(x)>=0 for x in A), "input profiles")
    d=sum(x["dimension"] for x in inp)
    W=[weight(S[a],A) for a in alphabet]
    require(d==170 and W==list(map(int,c["combined_weights"])), "combined profile")
    require("AHN" in S["B"] and "AHN" in S["N"], "shared box")
    k=A[0][alphabet.index("A")]*A[1][alphabet.index("H")]*A[2][alphabet.index("N")]
    require(k==int(c["isolated_count"]) and 0<k<=min(W[:2]), "isolated size")
    X=W.copy()
    X[0]-=k
    X[1]-=k
    old=weight(K,[W]*4)
    require(old==int(c["tang_M680"]), "Tang baseline")
    parts=c["residual_codes"]
    require(len(parts)==5, "four residual arities plus empty")
    for j,rows in enumerate(parts):
        checkcode(rows,j)
    m=[weight(rows,[X]*j) for j,rows in enumerate(parts)]
    require(m[0]==1 and m[4]==weight(K,[X]*4)==int(c["residual_R4"]), "residual certificates")
    # Recover the old terminal exactly by restricting its isolated positions.
    pieces=[]
    for mask in range(16):
        positions=[j for j in range(4) if mask>>j&1]
        words=[''.join(w[j] for j in range(4) if j not in positions) for w in K if all(w[j] in 'BN' for j in positions)]
        t=4-len(positions)
        checkcode(words,t)
        p=weight(words,[X]*t)
        require(m[t]>=p,"residual code loses an old conditional slice")
        pieces.append(k**len(positions)*p)
    require(sum(pieces)==old, "old conditional decomposition")
    N=sum(comb(4,j)*k**(4-j)*m[j] for j in range(5))
    require(N==int(c["new_N680"]) and N>old, "strictly larger code in 680 dimensions")
    def scaled(s):
        x=Fraction(s)
        return x.numerator,x.denominator
    a,b=scaled(c["finite_lower_decimal"])
    require(N*b**(4*d)>a**(4*d)>old*b**(4*d),"finite decimal comparison")
    a,b=scaled(c["lower_decimal"])
    rhs=a**d-k*b**d
    require(rhs>0 and m[4]*b**(4*d)>rhs**4,"asymptotic lower decimal")
    require(a**(4*d)>N*b**(4*d),"asymptotic comparison to both finite rates")
    print(f"PASS: N680 > Tang M680; finite root > {c['finite_lower_decimal']}")
    print(f"PASS: asymptotic lower bound > {c['lower_decimal']}")
    return A

def check_upstream(c, root, compact):
    # Execute only the pinned upstream Python and data after checking their exact bytes.
    import builtins
    import importlib.util
    root=Path(root).resolve()
    for name,h in c["upstream_files_sha256"].items():
        require(hashlib.sha256((root/name).read_bytes()).hexdigest()==h, "upstream hash: "+name)
    spec=importlib.util.spec_from_file_location("_tang_fixed",root/"check_c9.py")
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if compact:
        from shannon_c7_compact_count import install
        install()
    got={}
    oldprint=builtins.print
    oldargv=sys.argv
    def capture(*args,**kw):
        if args and str(args[0]).startswith("CERTIFIED  Theta"):
            z=sys._getframe(1).f_locals
            got.update({x["field"]:(list(z["vec"][x["field"]][0]),z["vec"][x["field"]][1]) for x in c["children"]})
            got["M"]=z["M"]
        oldprint(*args,**kw)
    try:
        builtins.print=capture
        sys.argv=[str(root/"check_c9.py"),str(root/"certificate.json")]
        require(mod.main()==0,"upstream certification")
    finally:
        builtins.print=oldprint
        sys.argv=oldargv
    require(got.get("M")==int(c["tang_M680"]), "upstream M")
    for ch in c["children"]:
        require(got.get(ch["field"])==(list(map(int,ch["weights"])),ch["dimension"]), "upstream field "+ch["field"])
    print("PASS: all three input profiles regenerated from the pinned 367-word data")

def main():
    if sys.flags.optimize:
        raise SystemExit("Run without -O; the optional upstream path uses assertions.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--upstream", help="optional checkout of Tang's fixed source")
    parser.add_argument("--compact", action="store_true", help="lower-memory independent neighborhood counter (NumPy); requires --upstream")
    args=parser.parse_args()
    c=json.loads(Path(__file__).with_name(CERT).read_text())
    require(not args.compact or args.upstream,"--compact requires --upstream")
    if args.upstream:
        check_upstream(c,args.upstream,args.compact)
    verify(c)
if __name__=="__main__":
    main()
