from pathlib import Path
import subprocess,runpy,argparse,tempfile,re
D=Path(__file__).resolve().parent
def run(t):
 t=Path(t).resolve();t.mkdir(exist_ok=True,parents=True)
 for name in ('population','arc','rows'):subprocess.run(['g++','-std=c++17','-O3','-fsanitize=undefined,bounds','-fno-sanitize-recover=all',str(D/(name+'.cpp')),'-o',str(t/name)],check=True)
 F=runpy.run_path(str(D/'types.py'));S=[0]*5;seen=set()
 for m,s,P in [(22,35,122),(23,37,126)]:
  O=s+2*m-61
  for h in F['okhist'](m,s,P):
   key=m,s,P,h;assert key not in seen;seen.add(key)
   stem=t/str((m,h));typ=stem.with_suffix('.typ');pp=stem.with_suffix('.pop');coll=stem.with_suffix('.col')
   T=list(F['histT'](m,s,h,O));assert len(T)<900
   st=''.join(' '.join(map(str,(i,e,g,a,b,c,v[0],v[1],v[3],v[4])))+'\n'for i,(e,g,a,b,c,v)in enumerate(T));typ.write_text(st)
   with pp.open('w')as o:r=subprocess.run([str(t/'population'),*map(str,(m,s,O,h[0],h[1],h[3],h[4]))],input=st,text=True,stdout=o,stderr=subprocess.PIPE,check=True)
   raw,keep=map(int,re.fullmatch(r'pops (\d+) (\d+)',r.stderr.splitlines()[0]).groups())
   with pp.open()as f,coll.open('w')as o:r=subprocess.run([str(t/'arc'),str(typ)],stdin=f,stdout=o,stderr=subprocess.PIPE,text=True,check=True)
   n,ref=map(int,re.fullmatch(r'(\d+) -> (\d+)\n',r.stderr).groups());assert n==keep
   with coll.open()as f:r=subprocess.run([str(t/'rows'),str(typ)],stdin=f,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True)
   n,left,nodes,hosts,unk=map(int,re.fullmatch(r'(\d+) -> (\d+) nodes (\d+) H (\d+) U (\d+)\n',r.stderr).groups())
   assert n==ref and left==hosts==unk==0 and not r.stdout
   S=[a+b for a,b in zip(S,(raw,keep,ref,nodes,hosts))];print(m,s,P,h,len(T),raw,keep,ref,nodes,hosts,flush=True)
 assert len(seen)==5 and S==[64528,49701,5885,718035,0],S
 print('PASS: five spectra; complete totals',*S,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--workdir');a=ap.parse_args()
 if a.workdir:run(a.workdir)
 else:
  with tempfile.TemporaryDirectory()as td:run(td)
