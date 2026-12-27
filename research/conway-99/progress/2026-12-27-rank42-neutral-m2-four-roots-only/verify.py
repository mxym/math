from pathlib import Path
import sys,json,base64,zlib
pp={'__name__':'prev'};exec((Path(sys.argv[5])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],pp);globals().update({k:v for k,v in pp.items()if not k.startswith('__')})
exec((Path(sys.argv[6])/'geometry.py').read_text())
exec((Path(__file__).parent/'hall.py').read_text())
def run(pr):
 cases=list(p2cases());e,T,m,sz=120,6,2,0;xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));U=uniqueM(A,3,m,sz);V=richA(A,signednear(A,U,e,T,m,sz,4,1,1,14,5,True),5,True)
 assert set(pr)=={'142,5,0','147,5,0','147,5,1'}
 ms=[]
 for key in sorted(pr):
  i,t,h=map(int,key.split(','));model,enc=pr[key];assert model==('hall'if i==142 else'transport')
  E,b,L,d=(hallform if i==142 else trans)(A,V,cases[i],(h,));y=json.loads(zlib.decompress(base64.b64decode(enc)));ms.append(ck(vstack([E,-L],format='csr'),np.r_[b,-d.astype(np.int64)],len(b),y));print(key,ms[-1],flush=True)
 print('PASS neutral m2 6 -> 4 roots, three prices',sum(q[0]for q in ms),'columns, min margin',min(q[1]for q in ms))
if __name__=='__main__':run(json.loads((Path(__file__).parent/'prices.json').read_text()))
