"""Recirculating free-coordinate cylinders for C7; ordinary Python 3.9+."""
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
import hashlib, json, sys
FAR=set('BO BH BV NA ND NO NH NV AD AH DV'.split())
FAR|={s[::-1] for s in FAR}
ABC='BNADOHV'
W=(7,15,12)
PENT={"B":["ABH","BBB","BVA","DBV","HDD","HDN","HND","NAH","NDV","NHD","VAB","VDA","VNA"],"A":["AAH","ABB","AVA","DDH","DNV","N*A","NAN"],"D":["ADV","ANV","DAV","DBB","DHA","N*D","NDN","NNN"],"H":["HNN","HVV","NHN","NNH"],"V":["NNV","NVN","VNN","VVV"],"I":["AHD","AHN","DVD","DVN"]}
NEEDS=('BH','BV','AD','AH','DV')
def test(c,m):
    if not c: raise ValueError(m)
def sep(u,v):
    return any(a+b in FAR for a,b in zip(u,v))
def nth(x): return Fraction(x)**5-2
def mass(w,rows,t=None):
    return prod((t**W[i%3] if a=='*' else rows[i%3][ABC.index(a)]) for i,a in enumerate(w))
def algebra(rows):
    for k,S in PENT.items():
        test(len(S)==len(set(S)) and all(len(w)==3 and set(w)<=set(ABC+'*') for w in S),'words')
        test(all(sep(u,v)for u,v in combinations(S,2)),'within '+k)
        for l,T in PENT.items():
            if l!=k and ('I' in (k,l) or k+l in NEEDS or l+k in NEEDS):
                test(all(sep(u,v)for u in S for v in T),'cross '+k+l)
    poly={l:{}for l in PENT}
    for l,Sw in PENT.items():
        for w in Sw:
            exp=sum(W[i] for i,a in enumerate(w)if a=='*')
            poly[l][exp]=poly[l].get(exp,0)+mass(w,rows,1)
    # This fixed template needs a constant B, H, V, I and an affine polynomial in t^15 for A+D.
    for l in 'BHVI':test(set(poly[l])=={0},'constant '+l)
    for l in 'AD':test(set(poly[l])<={0,15},'width-15 recursion')
    j,b=poly['I'][0],poly['B'][0];hh=poly['H'][0]+poly['V'][0]
    x=sum(poly[l].get(0,0)for l in 'AD');z=sum(poly[l].get(15,0)for l in 'AD')
    def sign(t):return (t**34-j)**2-b*b-hh*(x+z*t**15)
    # From the previous certified bound the true capacity lies in the monotone region.
    old=nth('3.258839715107569');test(old**34>j and 68*old**19*(old**34-j)>15*hh*z,'derivative')
    lo=nth('3.258840558337903');hi=nth('3.258840558337904')
    test(old<lo<hi and sign(lo)<0<sign(hi),'new strict root interval')
    return j,b,hh,x,z
def open_pair_rows(two,rows):
    J=set(two['B']) & set(two['N']);S={l:set(ws)-J for l,ws in two.items()}
    C={q+r for a,b in ('BB','HN','HA','VD','DH','NV','AV')for q in S[a]for r in S[b]}
    test(len(C)==369 and all(sep(q,r)for q,r in combinations(C,2)),'frozen two-box regular pair')
    boxes=['*VD'+w for w in sorted(S['V'])]+[w+'*VD' for w in sorted(S['H'])]
    keep=set(C);mul=0;m7=rows[0][0]+rows[0][5]
    for w in boxes:
        i=w.index('*');old={q for q in C if all(b=='*'or a==b for a,b in zip(q,w))}
        test({q[i]for q in old}==set('BH')and len(old)==2,'two finite fillings')
        test(old<=keep,'disjoint covered boxes');keep-=old
        test(all(sep(w,j)for j in C-old),'free versus other pair cells')
        test(all(sep(w[a:a+3],j)for a in (0,3)for j in J),'free versus marked types')
        mul+=mass(w,rows,1)
    test(all(sep(u,v)for u,v in combinations(boxes,2)),'different free cylinders')
    test(sum(mass(w,rows)for w in C)==sum(mass(w,rows)for w in keep)+mul*m7,'cylinder decomposition')
    return mul
def dp(P,K):
    Q=lambda i,t:P[i][2]*P[t][2]+P[i][3]*P[t][4]+P[i][4]*P[t][3]
    F=[1];U=[list(p[-1]for p in P)]
    for k in range(1,K+1):
        g=[365*F[k-1]];u=[[365*v]for v in U[k-1]]
        if k>=2:
            g.append(133289*F[k-2])
            for i,v in enumerate(U[k-2]):u[i].append(133289*v)
        for t,(d,j,*rest)in enumerate(P):
            if d>k:continue
            g.append(j*F[k-d]+U[k-d][t])
            for i in range(len(P)):u[i].append(j*U[k-d][i]+Q(i,t)*F[k-d])
        F.append(max(g));U.append([max(v)for v in u])
    return F,U
def run(c,f,old):
    rows=[list(map(int,r))for r in c['child_rows']];algebra(rows);P=old.profiles(c,f)
    two={k:list(ws)for k,ws in f['S3b'].items()};two['N']=['DVN'if w=='DHN'else w for w in two['N']]
    # The older adaptive DP uses the unswapped last right orientation of child g0.
    # Recover its actual seven label weights instead of assuming physical identity.
    L,N=c['patterns']['P15X'][:2];g=(365,8,365,320,26,19)
    for k in (3,4,5,6):
        side=tuple(map(int,c['books'][str(k)]));v=old.het(L,g,N,side,side)
        if k==6:break
        own=(L[2],L[2]-L[3]);L,N=old.het(L,g,L[2:],own,own),v[2:]
    a,t,s,o,h,vv=v;rr=[[a-t,o,vv,h,t,t,t],*rows[1:]]
    test(old.rule(two,rr)==P[6][1:],'ordinary width-34 bank type')
    mul=open_pair_rows(two,rr);m7=a;m12=rr[2][0]+rr[2][5];m2=c['patterns']['P10'][0][0]
    test(m2==133289 and m12*m2>m7**2,'strict independent 12+2 pooling of 7+7')
    F,U=dp(P,136);z=6;d,j,b,x,h,p=P[z];test(d==34,'width');Q=b*b+2*x*h
    test(all(F[k]==j*F[k-d]+U[k-d][z]for k in (136,68)),'optimal free forks')
    test(all(U[k][z]==j*U[k-d][z]+Q*F[k-d]for k in (102,34)),'optimal pending forks')
    orig=old.outer(136,F);inc=mul**2*(m12*m2-m7*m7);new=orig+inc
    test(hashlib.sha256(str(orig).encode()).hexdigest()=='2ebed051f0613cb54269303be5b44d2a5c0a5786a47416f8a9aa965eb13411b5','preceding 680 code')
    LO=3258839473706769
    s=str(new);digest=hashlib.sha256(s.encode()).hexdigest()
    print('finite sizes:',len(s),'digits; sha256',digest)
    print('gain:',str(inc))
    test(LO**680 < new*10**(15*680)<(LO+1)**680,'finite strict root interval')
    test(digest=='70dd8b67dd6b8f163dbfbbad5e684c32fdff0ae3f34a0e2f2f6c79e60f29c9bd','new pinned finite integer')
    print('PASS: 16 finite inner product cells, 8 lifted cylinders, four optimal unmarked recursive forks')
    print('PASS: Theta(C7)>3.258840558337903')
    return new,inc
if __name__=='__main__':
    import importlib.util
    root=Path(__file__).resolve().parent
    path=root/'verify_shannon_c7_marked_terminal.py'
    test(hashlib.sha256(path.read_bytes()).hexdigest()=='73b528e4be97a8c4689f1568d94e1a866f792a202573682473fc7b2ab98f7d47','marked checker pin')
    spec=importlib.util.spec_from_file_location('marked',path);old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    z=[]
    for name,want in old.BASES.items():
        raw=(root/name).read_bytes();test(hashlib.sha256(raw).hexdigest()==want,'pinned input '+name);z.append(json.loads(raw))
    run(*z,old)
