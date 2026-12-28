"""Full all-rank 39-site low-stratum replay; standard library and C++17."""
from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
from itertools import combinations
import os,sys,subprocess as sp,hashlib,json,gzip,base64,runpy
H=Path(__file__).resolve().parent
def run(args,path,src=None):
    with open(src if src else os.devnull,'rb')as f,open(path,'wb')as o:
        s=sp.run(args,stdin=f,stdout=o,stderr=sp.PIPE,check=True);print(s.stderr.decode().strip(),flush=True)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb')as f:
        for q in iter(lambda:f.read(1<<20),b''):h.update(q)
    return h.hexdigest()
def dual(a,C,y):
    q=[(i,j)for i in range(39)for j in range(i)if 2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()>0]
    rr=[60]+[14-h.bit_count()for h in a]+[2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()for i,j in q]
    d=dict(y);assert len(d)==len(y)and all(type(k)is int and 0<=k<len(rr)and type(v)is int for k,v in d.items()); yy=[d.get(i,0)for i in range(len(rr))];gp=-sum(x*y for x,y in zip(rr,yy));assert gp>0
    iq={t:yy[40+j]for j,t in enumerate(q)}
    for m in C:
        pts=[i for i in range(39)if m>>i&1];v=yy[0]+sum(yy[i+1]for i in pts)+sum(iq[j,i]for i,j in combinations(pts,2));assert v>=0
    return gp
def main():
  with TemporaryDirectory()as td:
    d=Path(td);make=runpy.run_path(str(H/'material.py'))['make']
    for nm in ['atlas','wires','canon','screen','rights','allcols']:
        sp.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(H/(nm+'.cpp')),'-o',str(d/nm)],check=True)
    run([d/'atlas'],d/'a');run([d/'wires','save'],d/'w',d/'a');run([d/'canon','save'],d/'c',d/'w')
    assert sha(d/'a')=='fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567' and sha(d/'w')=='6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'
    run([d/'screen'],d/'m',d/'c');runpy.run_path(str(H/'rnk.py'))['sift'](d/'m',d/'l');run([d/'rights','save'],d/'r',d/'l')
    data=[list(map(int,v.split()))for v in (d/'r').read_text().splitlines()];assert len(data)==6910
    cnt=Counter((t[6],t[7])for t in data);assert cnt=={(4,3):1,(5,1):13,(5,3):9,(6,1):497,(6,2):14,(6,3):197,(7,1):2799,(7,2):204,(7,3):3176}
    text=b''.join(p.read_bytes().strip()for p in sorted(H.glob('prices*.b64')));raw=gzip.decompress(base64.b64decode(text,validate=True));assert hashlib.sha256(raw).hexdigest()==(H/'prices.sha256').read_text().strip();pr=json.loads(raw)
    cols=0;g=[]
    for label,test in [('rank34',lambda x:x<=5),('rank35',lambda x:x==6)]:
        filtered=[t[:7]for t in data if test(t[6])and t[7]==3];assert len(filtered)==(10 if label=='rank34'else 197)
        (d/'chosen').write_text(''.join(' '.join(map(str,t))+'\n'for t in filtered));run([d/'allcols'],d/'cols',d/'chosen')
        allcols=(d/'cols').read_text().splitlines();assert len(allcols)==len(filtered)
        for i,(t,row)in enumerate(zip(filtered,allcols)):
            n,*cc=map(int,row.split());assert n==len(cc)==len(set(cc));a=make(*t[1:5]);g.append(dual(a,cc,pr.pop(label+':'+str(i))));cols+=n
    assert not pr;print('PASS: 731 literal reduced charts of real rank <=35; 524 missing row/Hall, remaining 207 exact prices,',cols,'allowed exterior masks total; min gap',min(g),flush=True)
if __name__=='__main__':main()
