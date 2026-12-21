"""Replay rational duals and reconstruct all input rows on the public two atlases."""
from pathlib import Path
from fractions import Fraction as F
from ast import literal_eval as lit
import gzip, json, sys, re
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'2026-12-22-rank42-28-middle-cocliques/source/unpublished-neighbor-sieve/shared-norm-18'))
from site_degree_ten import admissible, orbit, values
def get(p): return json.load(gzip.open(p) if str(p).endswith('.gz') else open(p))
def rf(r): return tuple(map(F,r))
def add(*p): return tuple(sum(c*x for (c,r),x in zip(p,z)) for z in zip(*(r for c,r in p)))
orig,joint=sys.argv[1:]
certs=get(D/"integer-duals.json.gz")
assert tuple(d["mode"] for d in certs)==("U","Ban55",*(f"M{k}" for k in range(48,55)))
x,J=get(orig),get(joint); n=len(x['basis']); m=J['n']; assert (n,m)==(107,57)
At={k:rf(r) for k,r in x['ie']}; Nv={k:rf(r) for k,r in x['native'].items()}
def L(r): return r[:-1]+(F(0),)*m+r[-1:]
def H(r): return (F(0),)*(n-1)+rf(r)
one=Nv['_o']; assert one==(F(0),)*(n-1)+(F(1),)
q123=H(J['target']['(1, 23, -3)']); q230=H(J['target']['(2, 30, 8)'])
def W(a): return Nv["nonneg"+str(('W',a))]
def typed(k): return k in '016 018 020 024 026 121 125 127 226 228 230 337'.split()
def rhsrow(k,t,mode):
    Lt=(lambda x:x) if mode=='U' else L
    if k in At: return Lt(At[k])
    if k=='F128': return Lt(add((4,one),(-1,Nv['G014'])))
    if k=='127from016': return Lt(add((8,Nv['U127']),(-8,Nv['U016'])))
    if k=='extreme339cap2':
        return add((2,L(Nv['C339'])),(-44,L(Nv['C222'])),(7,L(Nv['C014'])),(-t,q123),(22*t-462,L(one)))
    if k=='Fle2': return L(add((2,one),(-1,Nv['C014'])))
    if k.startswith('new'): return H(J['rows'][int(k[3:])])
    if k=='Mfixed': return L(add((1,Nv['C222']),(-t,one)))
    if k.startswith('abs:'):
        typ=k[4:]; assert typed(typ) and typ not in ('026','125','230')
        return Lt(tuple(8*v for v in Nv['U'+typ]))
    if k.startswith('join'):
        a,s=lit(k[4:])
        return add((1,H(J['sh'][k[4:]])),*[(-1,L(W(g))) for u in values(a,s) if admissible(g:=orbit((a,s,u)))])
    if k.startswith('sit'):
        return add((1,H(J['at'][k[3:]])),(-1,L(W(orbit(lit(k[3:]))))))
    raise AssertionError(k)
for d in certs:
    mode=d['mode']; assert d['face']=='026,125,230'
    t=int(mode[1:]) if re.fullmatch(r'M\d+',mode) else None
    target=rf(d['target']); b=F(d['bound'])
    if mode=='U':
        want=add((-1,Nv['C222'])); unit=one
        assert b==F(-337,6)
    elif mode=='Ban55':
        want=add((-1,L(Nv['C222']))); unit=L(one)
        assert b==F(-325,6)
    else:
        assert t is not None
        want=add((t,q230),(-27,L(Nv['U230']))); unit=L(one)
    assert target==want
    assert add((1,target),(-b,unit),*[(-F(w),rf(r)) for k,w,r in d['lhs_i']+d['lhs_e']])==(F(0),)*len(target)
    for k,w,r in d['lhs_i']:
        assert F(w)>=0 and rf(r)==rhsrow(k,t,mode),(mode,k)
        assert k!='Fle2' or mode=='Ban55', "F≤2 is used only in the M≤54 bound"
    for k,w,r in d['lhs_e']: assert rf(r)==rhsrow(k,t,mode),(mode,k)
    print(mode,b,len(d['lhs_i']),len(d['lhs_e']), 'source rows verified')
    if t:
        y=8*b/(t-27)
        print('    #rich at least',-(-y.numerator//y.denominator))

    if t:
        rich=-(-y.numerator//y.denominator)
        k=-(-rich//16) # One of eight classes, then at least half off the matching.
        d0,r0=divmod(28*k,t)
        co=(t-r0)*d0*(d0-1)//2+r0*d0*(d0+1)//2
        p=k*(k-1)//2
        common=-(-co//p)
        assert rich>=60 and common>=14
        print('    at least',common,'shared cocliques for a non-Fano same-class pair')
