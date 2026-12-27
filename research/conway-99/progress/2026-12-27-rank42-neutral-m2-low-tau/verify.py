from pathlib import Path
import sys,json,zlib,base64
pp={'__name__':'prev'};exec((Path(sys.argv[5])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],pp);globals().update({k:v for k,v in pp.items()if not k.startswith('__')})
exec((Path(sys.argv[6])/'geometry.py').read_text());exec((Path(__file__).parent/'transversal.py').read_text())
def run(pr):
 cases=list(p2cases());e,T,m,sz=120,6,2,0;xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));U=uniqueM(A,3,m,sz);seen={};sv={}
 for i in (139,141,144,146):
  for tau in (5,6):
   if tau not in sv:sv[tau]=richA(A,signednear(A,U,e,T,m,sz,4,1,1,14,tau,True),tau,True)
   for hot in combinations(range(2),tau-4):
    key=','.join(map(str,[i,tau,*hot,1,-1,-1]));y=json.loads(zlib.decompress(base64.b64decode(pr[key])));E,b,L,d=Xplus(A,sv[tau],cases[i],hot,1);seen[key]=ck(vstack([E,-L],format='csr'),np.r_[b,-d.astype(np.int64)],len(b),y);print(key,seen[key],flush=True)
 assert seen.keys()==pr.keys()and len(seen)==12
 print('PASS all C4-anchored F4 pairs excluded on all four actual neutral roots:',sum(v[0]for v in seen.values()),'columns; min',min(v[1]for v in seen.values()))
if __name__=='__main__':run(json.loads((Path(__file__).parent/'prices.json').read_text()))
