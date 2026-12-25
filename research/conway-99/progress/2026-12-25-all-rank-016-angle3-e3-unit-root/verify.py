"""Rebuild both leaf alignments, name the unique exterior double, and check the actual 30-site extensions."""
import os,re,base64,zlib,hashlib,subprocess,sys,tempfile
from itertools import combinations
from pathlib import Path
D=Path(__file__).resolve().parent
PRE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else D.parent/'2026-12-25-all-rank-016-angle3-no-edgeless-026'
def run(cmd): return subprocess.run(list(map(str,cmd)),check=True,text=True,capture_output=True).stdout
def bm(x):return sum(1<<i for i in x)
P=(bm((0,1,*range(3,9))),bm((0,1,*range(16,22))))
F=(2**16-1,7+bm(range(16,29)))
def extension(A):
    n=len(A);assert n==29 and A[0]&A[1]==4
    # c=w+d_h has unique positive at h and all remaining entries in {-1,0}.
    w=[3*(i<2)-int((A[0]>>i)&1)-int((A[1]>>i)&1)-sum(((p>>i)&1)-(((f^p)>>i)&1) for p,f in zip(P,F))for i in range(n)]
    pos=bm(i for i,x in enumerate(w)if x==1);neg=bm(i for i,x in enumerate(w)if x==-1)
    assert pos.bit_count()==4 and min(w)==-1 and max(w)==1
    opt=[]
    for a in combinations(range(9,16),2):
        for b in combinations(range(22,29),2):
            # h cannot touch c: its edge to c would have both u,v as triangle caps.
            u=3|bm(a)|bm(b)
            if pos&~u or neg&u:continue
            if any((u&r).bit_count()+((u>>j)&1)>2 for j,r in enumerate(A)):continue
            if any((A[i]&A[j]).bit_count()+((A[i]>>j)&1)>=2 for i,j in combinations([i for i in range(n) if (u>>i)&1],2)):continue
            if any(any(((u>>i)&1)and not ((f>>i)&1)and (A[i]&p).bit_count()==2 for i in range(29)) for f,p in zip(F,P)):continue
            opt.append(u)
    assert 1<=len(opt)<=2,(pos,neg,opt)
    return [[r|(((u>>j)&1)<<29)for j,r in enumerate(A)]+[u]for u in sorted(opt)]
with tempfile.TemporaryDirectory() as t:
    T=Path(t)
    for source,exe in [(PRE/'joins.cpp','join'),(D/'stations30.cpp','check')]:
        run([os.environ.get('CXX','c++'),'-std=c++17','-O2',source,'-o',T/exe])
    grand=0
    for rev,(nsol,n) in enumerate([(2839,38),(2584,39)]):
        b=T/'board';out=run([T/'join',rev,0,3,13,0,b,13,3]);assert tuple(map(int,re.search(r'solutions (\d+) survivor (\d+)',out).groups()))==(nsol,n)
        data=zlib.decompress(base64.b64decode((D/f'price-{rev}.b64').read_bytes()))
        digest,_,tab=data.partition(b'\n');assert digest.decode()==hashlib.sha256(b.read_bytes()).hexdigest()
        ext=[a for l in b.read_text().splitlines()for a in extension(list(map(int,l.split())))];assert len(ext)==(52,39)[rev]
        b30=T/'b30';b30.write_text(''.join(' '.join(map(str,a))+'\n'for a in ext));pr=T/'price';pr.write_bytes(tab)
        result=run([T/'check',b30,pr]);print(rev,nsol,n,result.strip());grand+=int(re.search(r'(\d+) true-superset',result).group(1))
    print('PASS both alignments; 77 named 29-site cores, 91 candidate 30-site extensions,',grand,'exterior columns')
