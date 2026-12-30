from pathlib import Path
import json,sys,tempfile,subprocess,os,runpy
P=Path(__file__).resolve().parent
def main(basic,deep):
 g,fields,pin,proof=json.loads((P/'board.json').read_bytes());g=int(g);assert g==87110956825466350620561364164583316520960 and pin.bit_count()==2;ix=[k for k in range(17)if pin>>k&1];assert g>>(ix[1]*(ix[1]-1)//2+ix[0])&1
 props=runpy.run_path(str(deep/'projection.py'))['props'];stage=runpy.run_path(str(P/'short.py'))['short'];check=runpy.run_path(str(P/'price.py'))['check']
 with tempfile.TemporaryDirectory()as wd:
  W=Path(wd);cc=os.environ.get('CXX','c++')
  for src,n in [(basic/'station.cpp','station'),(P/'paired.cpp','paired')]:subprocess.run([cc,'-std=c++17','-O3','-fsanitize=signed-integer-overflow,shift','-fno-sanitize-recover=all',src,'-o',W/n],check=True)
  m=subprocess.run([W/'station','1'],input=f'{g>>128} {(g>>64)%(1<<64)} {g%(1<<64)}\n'.encode(),capture_output=True,check=True).stdout.decode().strip()
  ids,H,B,Y,V,E,D,L,U=stage(g,m,fields,props)
  rr=[[B[i],L[i],U[i],E[i],*Y[i],*V[i]]for i in ids];args=[[len(rr),14,D],*rr];inp=''.join(' '.join(map(str,row))+'\n'for row in args)
  out=subprocess.run([W/'paired'],input=inp.encode(),capture_output=True,check=True).stdout.decode().splitlines()
  bb=[];af=[]
  for line in out:
   s,a=line.split();bb.append(int(s));assert len(a)==len(out)and set(a)<=set('0123');af.append([int(c)for c in a])
  j0={b:i for i,b in enumerate(B)};ii=[j0[b]for b in bb];assert ii==sorted(set(ii))and len(ids)==931 and len(ii)==675
  h=[[9*((b>>i)&1)-2 for i in range(17)]for b in bb];G=H,bb,[L[i]for i in ii],[U[i]for i in ii],[Y[i]for i in ii],[V[i]for i in ii],[E[i]for i in ii],D,h
  target=sorted(b for b in bb if b&pin==pin);assert sorted(b for b,pr in proof)==target and len(target)==9
  S=[];mc=list(range(len(bb)))
  for b,pr in proof:
   k=bb.index(b);s=check(G,k,pr,mc,af[k]);S.append(s);print('PASS',k,b,s,flush=True)
  print('PASS short fields, starting/remaining marks, root columns, terms, min gap:',len(fields),len(ids),len(bb),sum(x[2]for x in S),sum(x[0]for x in S),min(x[1]for x in S))
if __name__=='__main__':
 args=[Path(x).resolve()for x in sys.argv[1:]]if len(sys.argv)>1 else [P.parent/'2026-12-30-native-seventeen-full-stations',P.parent/'2026-12-30-native-eighteen-span-fifteen'];main(*args)

