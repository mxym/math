"""Pin upstream sources; the only new original-coordinate inputs are two price files."""
from pathlib import Path
import hashlib,json,tempfile,subprocess,sys
here=Path(__file__).resolve().parent; main=here.parent
up=Path(sys.argv[1]).resolve();mirror=Path(sys.argv[2]).resolve();source=Path(sys.argv[3]).resolve()
def need(p,s):a=p.read_bytes();assert hashlib.sha256(a).hexdigest()==s,(p,s);return a.decode()
def run(x):subprocess.run(x,check=True)
def pick(s,a,b):assert s.count(a)==1,a;return s.replace(a,b)
prices=list(sorted(up.glob('p*.json')))+list(sorted(here.glob('p*.json')))
assert len(prices)==8
with tempfile.TemporaryDirectory()as tmp:
 ws=Path(tmp);fn=ws/'graph.cpp'
 src=need(mirror/'graph.cpp','06deea0dd3cdd957799c05a523136c949f4edfd08c3569ff1de1091e77716436')
 src=src[:src.index('int main(')]+'''int main(){n=9;k=0;U key=0;for(int i=0;i<3;i++)for(int j=3;j<6;j++)key|=p(i,j);key|=p(6,7)|p(7,8);key=canon(9,key);int count=0;for(U S:gen(n))if(bound(S)>=38){assert(S==key&&bound(S)==38);count++;}assert(count==1);printf("PASS unique K33 plus P3 at target 38\\n");}'''
 fn.write_text(src);run(['g++','-O3','-std=c++17',str(fn),'-o',str(ws/'gr')]);run([str(ws/'gr')])
 a=need(up/'verify.py','8e9c9f03e4d46e25d512b6cc18319c90750d7d01a725ab4fd01e6fcc8637a2a9')
 a=pick(a,"here=Path(__file__).resolve().parent",f'here=Path({str(main)!r})')
 a=pick(a,"sorted(here.glob('p*.json'))",str([str(p)for p in prices])+"")
 a=pick(a,'ob=json.loads(fn.read_text())','fn=Path(fn);ob=json.loads(fn.read_text())')
 a=pick(a,'assert sizes==[36,37,44,34,24,38]','assert sizes[:6]==[36,37,44,34,24,38] and sorted(sizes[6:])==[35,43]')
 (ws/'v.py').write_text(a);run([sys.executable,'-IB',str(ws/'v.py'),str(source),str(main/'2027-01-01-native236-odd-stock'/'rows.py')])
 a=need(up/'generate.py','bcec475a940ff14eba2fdd31b78e67e18d6a9514b1649ea9cf0d2a530af1af16')
 a=pick(a,'home=here.parent',f'home=Path({str(main)!r})')
 a=pick(a,"sorted(here.glob('p*.json'))","map(Path,"+str([str(p)for p in prices])+")")
 (ws/'g.py').write_text(a);run([sys.executable,'-IB',str(ws/'g.py'),str(ws/'coeff.inc')])
 a=need(up/'sweep.cpp','794d2007f5629c31a22a9cc37367d4f4e37085c4bb6bdaa257dac6425941424d')
 a=pick(a,'if(ML>MH)continue;','if(Q!=0||ML>MH)continue;')
 a=pick(a,'if(!Q&&b>ec(ae))continue;', '''if(!Q&&b>ec(ae))continue;
       const int tab[3][4]={{24,25,27,29},{31,32,35,37},{36,39,43,46}};
       if(ae>=7&&ae<=9&&ke<=3&&2*b>tab[ae-7][ke])continue;''')
 (ws/'s.cpp').write_text(a);run(['g++','-std=c++17','-O3',str(ws/'s.cpp'),'-o',str(ws/'s')])
 prev=[712,710,707,704,702,699,697,694,692];answer=[]
 for f,start in enumerate(prev):
  res=subprocess.run([str(ws/'s'),str(f),str(start),str(start+8)],text=True,capture_output=True,check=True)
  s=res.stdout.strip().splitlines();ex=res.stderr.strip().splitlines();assert len(s)==1
  vals=list(map(int,s[0].split()[1:]));assert vals[0]==f and vals[5]==0
  for n,line in enumerate(ex,start): assert line.startswith(f'check {f} {n} ')and line.endswith(' retained:0')
  assert start+len(ex)==vals[1];answer.append(vals[1]);print(res.stderr+res.stdout,end='',flush=True)
 assert answer==[713,711,708,705,702,700,697,695,693]
 print('PASS Q=0 conditional windows',answer,flush=True)
