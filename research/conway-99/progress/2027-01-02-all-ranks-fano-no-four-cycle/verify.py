"""Zhang, Yongxian. Reproduce the physical four-cycle exclusions with no rank filter."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
base = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
k24,k23,weak,both = ["2026-12-31-fano-global-no-k24","2026-12-31-fano-global-no-k23","2026-12-31-fano-four-cycles-weak-diagonal","2026-12-31-fano-no-four-cycle"]
inputs = """cb723bc86f3963c805a8c02c618673054ac15ade0b42f77cf266416433b61956  2026-12-31-fano-four-cycles-weak-diagonal/cases.py
8e3a91ee9050922d056f24091e982bdd14c073ab59251d4f343d4ea9a3af6659  2026-12-31-fano-four-cycles-weak-diagonal/ledger-11.jsonl
d1f79321541df94b116252d7bdaf649f810b37add43c574802e003c0980a7130  2026-12-31-fano-four-cycles-weak-diagonal/ledger-12.jsonl
5504a5bcda4e5449136bda0e57086eeed0fc500839091d78d6b5ee830cd3901d  2026-12-31-fano-global-no-k23/verify.py
00756ae6dcf3f6cf9a6770c90b96d53f7cfd57600699904a4c9d5630846819f7  2026-12-31-fano-global-no-k24/verify.py
4a49eb444a7d8d8bc2ae3abf1032fddf3821853c23a308868020340c1adcb746  2026-12-31-fano-no-four-cycle/prices-00.txt
d52c28caf980faf9b091212719e648554f9ddef7f79835d07ffefde33b43c3bb  2026-12-31-fano-no-four-cycle/prices-01.txt
da034e25c5bc8b8e3c040f8af13429a827d0ca3cea4326028304eb80583f574f  2026-12-31-fano-no-four-cycle/prices-02.txt
45ec7d337bc057c479553279404e8a7e28a76b0e3dafeb934c05e4b34a2ca5b3  2026-12-31-fano-no-four-cycle/prices-03.txt
8ac61098a8c6b3bb11098fbb2e634b355bc4653d5f4bc3cc06a459edb5af9871  2026-12-31-fano-no-four-cycle/prices-04.txt
1509518e989a80e025e4b34924c83a2f30e0aa857b85f3489d1f74489ff56aec  2026-12-31-fano-no-four-cycle/prices-05.txt
433ca8d6d14e75b1fb28b3264e31f2ed0bd1766d9db5bafc73cd7134dbef992f  2026-12-31-fano-no-four-cycle/verify.py
"""
def sha(data): return sha256(data).hexdigest()

# The small two-square calculation, independent of the census.
def square(a,b):
    return frozenset([a,b]+[7+t for t in range(1,8)
                         if (a&t).bit_count()%2 and (b&t).bit_count()%2])
def holes(S):
    a,b,c,d=sorted(S)
    return {a^b,7+((c-7)^(d-7))}
sq=[square(a,b) for a,b in combinations(range(1,8),2)]
assert len(set(sq))==21
sizes=[0,0,0]
for S,T in combinations(sq,2):
    U=S&T
    X=S&holes(T)
    Y=T&holes(S)
    sizes[len(U)]+=1
    if len(U)==2:
        assert not X and not Y and min(U)<=7<max(U)
    else:
        assert len(X)==len(Y)==1
        if U:
            assert (min(X)>7)==(min(Y)>7)==(min(U)>7)
        else:
            assert (min(X)>7)!=(min(Y)>7)
print("intersection sizes 0,1,2:", sizes, flush=True)
assert sum(sizes)==210

with TemporaryDirectory() as td:
    td=Path(td)
    for line in inputs.splitlines():
        h,name=line.split()
        content=(base/name).read_bytes()
        assert sha(content)==h
        (td/name).parent.mkdir(exist_ok=True)
        (td/name).write_bytes(content)
    # Delete the K24 determinant function and main program altogether.
    # Carry the new content hashes forward along the three pinned imports.
    def edit(folder,name,operation):
        p=td/folder/name
        old=p.read_bytes()
        new=operation(old.decode()).encode()
        assert old!=new
        p.write_bytes(new)
        return sha(old),sha(new)
    def replacepin(source,pair):
        assert source.count(pair[0])==1
        return source.replace(*pair)
    def strip24(s):
        core=s[:s.index("def rankdet(")]+s[s.index("def pairdom("):s.index("def main(")]
        assert "rankdet" not in core and "%7" not in core
        return core
    h=edit(k24,"verify.py",strip24)
    h=edit(k23,"verify.py",lambda s:replacepin(s[:s.index("def main(")],h))
    h=edit(weak,"cases.py",lambda s:replacepin(s[:s.index("def cert(")]+s[s.index("def check("):],h))
    edit(both,"verify.py",lambda s:replacepin(s,h))

    def check(folder,name,args,tail):
        result=run([sys.executable,"-IBu",str(td/folder/name),*args],capture_output=True,text=True)
        if result.returncode:
            raise RuntimeError(result.stdout+result.stderr)
        print(result.stdout,end="",flush=True)
        for token in tail: assert token in result.stdout,token
    check(weak,"cases.py",["verify","11"],["domain 11 120 1072 543","451529 848 1"])
    check(weak,"cases.py",["verify","12"],["domain 12 266 2146 596","491671 650 1"])
    check(both,"verify.py",[],["domain 22 29 6796 1192","kept 65 columns 956769 price-terms 50920 min 1",
          "pairs 2218 all branches","'full:inconsistent': 224","'exterior-columns': 198831"])
print("PASS: no physical Fano four-cycle in any rank.",flush=True)
