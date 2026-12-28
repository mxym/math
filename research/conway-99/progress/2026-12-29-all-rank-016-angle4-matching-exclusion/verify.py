"""From scratch: matching nuclei to complete physical H28s, transports, and every terminal exact receipt."""
from pathlib import Path
import argparse,collections,hashlib,runpy,tempfile
D=Path(__file__).resolve().parent
def s(n):return runpy.run_path(str(D/n))
def main():
 a=argparse.ArgumentParser();a.add_argument('--books',type=Path,default=D);q=a.parse_args()
 rp=s('replay.py');meta,book=s('book.py')['read'](q.books);material=s('margins.py')['material'];tree=s('trial.py')['verify'];tot=collections.Counter();tails=collections.Counter()
 with tempfile.TemporaryDirectory()as nm:
  td=Path(nm);rows=rp['domain'](td);assert len(rows)==meta['boards']==1328
  h=hashlib.sha256(('\n'.join(rows)+'\n').encode()).hexdigest();assert h==meta['domain']=='f29b308ad014a9fddd036f44a84e4904935abaf0594aae11a8a5c22ca486e3c0';R=s('symmetry.py')['groups'](rows);assert len(book)==len(set(R.values()))==meta['orbits']==847
  assert {R[j]for j in book}==set(R.values())
  print('literal rooted pairs 36 -> 16; physical extensions after local filters',len(rows),h,'exact native-transport classes',len(book),flush=True)
  for t,(j,ans)in enumerate(sorted(book.items())):
   if ans[0]=='t':tree(rows[j],ans[1],tails);tot['tree']+=1;continue
   z=rows[j].split();k,id=map(int,z[1:3]);G=list(map(int,z[3:]));V,ch,B,C,r,ne=material(k,id,G)
   if ans[0]=='p':rp['checkprice'](C,r,ne,ans[1]);tot['price']+=1
   elif ans[0]=='d':assert rp['dfs'](B,r,ne,V,ans[1]+1,td/'exactpack')==(0,ans[1],ans[2]);tot['DFS']+=1
   else:raise ValueError('bad mode')
   if (t+1)%100==0:print('checked',t+1,dict(tot),flush=True)
  assert sum(tot.values())==len(book);print('FULL 2K2 EXCLUSION',dict(tot),'tree accounting',dict(tails),'all 1328 covered; PASS',flush=True)
if __name__=='__main__':main()
