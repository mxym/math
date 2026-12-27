from pathlib import Path
import sys,json,zlib,base64
pp={'__name__':'prev'};exec((Path(sys.argv[5])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],pp);globals().update({k:v for k,v in pp.items()if not k.startswith('__')})
exec((Path(__file__).parent/'geometry.py').read_text())
def run(pr):
 cases=list(p2cases());e,T,m,sz=120,6,2,0;xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));U=uniqueM(A,3,m,sz);cacheM={};closed=[];passed={}
 for i in range(137,148):
  sig,L3,L4,FF=cases[i];q=sig.index(-1);mt=sig[q^1];assert mt==1 and all(sig[l^1]==0 for l in L4)
  seen=0
  for tau in (5,6):
   if tau not in cacheM:cacheM[tau]=richA(A,signednear(A,U,e,T,m,sz,4,1,1,14,tau,True),tau,True)
   V=cacheM[tau]
   for hot in combinations(range(2),tau-4):
    key=','.join(map(str,[i,tau,*hot]))
    if key not in pr:continue
    typ,enc=pr[key];ray=json.loads(zlib.decompress(base64.b64decode(enc)))
    assert typ in ('paired','transport');sols=[]
    for v in ([1,0]if typ=='paired' else[None]):
     M=pairedP(A,V,cases[i],hot,v)if typ=='paired' else trans(A,V,cases[i],hot)
     E,b,L,d=M
     try:sols.append(ck(vstack([E,-L],format='csr'),np.r_[b,-d.astype(np.int64)],len(b),ray));break
     except (AssertionError,IndexError):pass
    assert sols,key;passed[key]=sols[0];seen+=1;print(key,typ,sols[0],flush=True)
  if seen==3:closed.append(i)
 assert passed.keys()==pr.keys()and closed==[137,138,140,143,145]
 print('PASS 11 -> 6',closed,'exact prices',len(pr),'coverage',sum(s[0]for s in passed.values()),'least strict margin',min(s[1]for s in passed.values()))
if __name__=='__main__':
 pr={}
 for p in sorted(Path(__file__).parent.glob('prices-*.json')):d=json.loads(p.read_text());assert not pr.keys()&d.keys();pr.update(d)
 run(pr)
