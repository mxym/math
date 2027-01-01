"""Zhang, Yongxian. Excluded maximum-size ordinary star on thirteen active tips."""
from pathlib import Path
from hashlib import sha256
import argparse,tempfile,subprocess
here=Path(__file__).resolve().parent
def main():
 if not __debug__:raise RuntimeError('run with assertions enabled')
 p=argparse.ArgumentParser()
 p.add_argument('--up',type=Path,default=here.parent/'2027-01-02-ordinary-eleven-two-peripheral')
 p.add_argument('--gen',type=Path,default=here.parent/'2027-01-02-ordinary-coedge-cap-thirteen')
 p.add_argument('--central',type=Path,default=here.parent/'2027-01-02-ordinary-twelve-endpoint')
 a=p.parse_args()
 files={'edgegraphs':(a.gen,'6e7aba8fb37325b84d8902f60bbcf88bf7357db4cafd3ddf8474a94eebb7a3ff'),
        'parts':(a.gen,'e520ced85f384a60acb3a992b1ad5afe57a5499ee36c5bcce397cbe859accd7d'),
        'finite':(a.up,'a4b637696e7495ded2ec59f2f070a540c131e90974d5396dbc61e1a0c526a1b1'),
        'screen':(a.central,'4cec7a933ccd0d3826d13c2e3652bdf5e8303396002c044f209944ef0f04f5c9'),
        'gram':(a.central,'d8fe1582263167519f1e38ce52c588abcf98eea29bd79cc69062d2f98b98ff7b'),
        'check11':(here,None)}
 with tempfile.TemporaryDirectory() as t:
  def run(name,*args,data=None):
   return subprocess.run([str(Path(t)/name),*map(str,args)],input=data,capture_output=True,text=True,check=True)
  for name,(root,h) in files.items():
   f=root/(name+'.cpp')
   if h:assert sha256(f.read_bytes()).hexdigest()==h
   subprocess.run(['c++','-O3','-std=c++17',str(f),'-o',str(Path(t)/name)],check=True)
  raw=(a.central/'rooted.cpp').read_bytes()
  assert sha256(raw).hexdigest()=='03df2bfbc74d859b4d06eb07b488603835f4362ead0c17c90d780a6482f7f82e'
  code=raw.decode()
  # Eleven active labels, and a permanent twelfth label of degree zero.
  for old,new in [('if(x==12){go();return;}','if(x==11){go();return;}'),
                  ('norm[4]==12&&','norm[4]==11&&'),('norm[4]==36);','norm[4]==33);')]:
   assert code.count(old)==1
   code=code.replace(old,new)
  src=Path(t)/'rooted.cpp'
  src.write_text(code)
  subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',str(Path(t)/'rooted')],check=True)
  pending=[]
  for i,(n,r) in enumerate([(1976,47),(3492,2),(12746,35),(20530,20),(8990,4),(899,0)]):
   gen=run('rooted',0,i,11-2*i,i)
   assert len(gen.stdout.splitlines())==n
   pre=run('screen',11,data=gen.stdout)
   assert len(pre.stdout.splitlines())==r
   for line in pre.stdout.splitlines():
    label,*S=line.split()
    assert label in ('1','2') and len(S)==11
    pending.append(' '.join(S))
   print('central',i,n,r,flush=True)
  assert len(pending)==108
  C=run('gram',11,1,data='\n'.join(pending)+'\n')
  grams=[(int(i),z)for i,z in map(str.split,C.stdout.splitlines())]
  assert len(grams)==2253
  D=run('check11',0,data=''.join(pending[i]+' '+z+'\n'for i,z in grams))
  assert D.stdout.split()[2:4]==['records','2253'] and int(D.stdout.split()[-1])<12
  print('central',D.stdout.strip(),flush=True)
  for y,g,b,n,s,m in [(1,55703,4016,5786,64,1412),(2,213590,151761,60344,262,10151)]:
   A=run('edgegraphs',10,9,1,12+2*y)
   B=run('parts',10,y,data=A.stdout)
   assert B.stderr.strip()==f'graphs {g} assignments {b} designs {n}'
   boards=B.stdout.splitlines()
   assert len(boards)==n
   C=run('finite',11,data=B.stdout)
   assert C.stderr.split()[:5]==['total',str(n),'0','0','calls']
   grams=[(int(p),z)for p,z in map(str.split,C.stdout.splitlines())]
   assert len(grams)==m and len(set(i for i,z in grams))==s
   print('tested',n,'designs, survivors:',s,'boards,',m,'Gram records',flush=True)
   data=''.join(boards[i].strip()+' '+z+'\n'for i,z in grams)
   D=run('check11',y,data=data)
   v=D.stdout.split()
   assert v[:4]==['peripheral',str(y),'records',str(m)] and v[-2]=='max' and int(v[-1])<12
   print(D.stdout.strip(),flush=True)
  print('PASS: no 23 ordinary lines on thirteen active tips.')
if __name__=='__main__':main()
