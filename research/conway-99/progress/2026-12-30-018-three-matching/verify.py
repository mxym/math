from pathlib import Path
import runpy,hashlib,base64,gzip,json
def main():
 root=Path(__file__).resolve().parent;mod=runpy.run_path(str(root/'model.py'))
 cols,solo,joint,dual=[mod[k]for k in ['columns','solo','joint','dual']]
 atlas=root/'cores.json';assert hashlib.sha256(atlas.read_bytes()).hexdigest()=='1725f9d37c8befe2ac0491aee1aeb5f8f485ded0084ec0f00b1df6764140dd0d'
 C=json.loads(atlas.read_text());s=(root/'proof.b64').read_bytes();raw=gzip.decompress(base64.b64decode(s));assert hashlib.sha256(raw).hexdigest()=='c2642fedf9160034418a145324dbea2bd8eb86681757a76f0f845482bdbdba34'
 Z=json.loads(raw);assert len(C)==len(Z)==26
 K,S,sc,N,E,V=0,0,0,0,0,0
 for ci,case in enumerate(Z):
  b=cols(C[ci]);K+=len(b[-1]);used=set()
  for ix0,p in case['solo'].items():
   ix=int(ix0);assert 0<=ix<len(b[-1])and ix not in used;used.add(ix)
   col,rhs=solo(b,ix);bound,u,v=dual(rhs,col,len(rhs),p,0)
   assert u>=0 and bound<0
   S+=1;sc+=len(col)
  alive=[i for i in range(len(b[-1]))if i not in used]
  def tree(p,fix):
   nonlocal E,N,V
   if len(p)==3:
    i,x,y=p;assert 0<=i<len(alive)and all(j!=i for j,h in fix)
    N+=1;tree(x,fix+[(i,0)]);tree(y,fix+[(i,1)]);return
   assert len(p)==2;den,y=p;assert type(den)is int and den>=0
   col,rhs,nr=joint(b,alive,10,fix);bound,u,v=dual(rhs,col,nr,y,len(alive))
   assert u>=0 and v>=den and bound<9*den
   E+=1;V+=len(col)
  tree(case['tree'],[])
  print(ci,len(b[-1]),len(used),flush=True)
 print('PASS',K,'eligible matching keys;',S,'one-key exclusions over',sc,'exterior columns;',N,'choice branches,',E,'exact leaves over',V,'columns; degree <=8.')
if __name__=='__main__':main()
