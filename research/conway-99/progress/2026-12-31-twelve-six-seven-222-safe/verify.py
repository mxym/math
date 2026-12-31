"""Replay both source domains, admitting all charge-two norm-22 fields."""
from pathlib import Path
import sys,json,tempfile,hashlib,subprocess,collections,importlib.util
OLD3='f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7'
def H(b):return hashlib.sha256(b).hexdigest()
def main():
 ds=[Path(p).resolve()for p in sys.argv[1:]];assert len(ds)==2
 with tempfile.TemporaryDirectory()as tmp:
  tmp=Path(tmp);src=(ds[0]/'third.cc').read_bytes();assert H(src)==OLD3 and (ds[1]/'third.cc').read_bytes()==src
  old=b'q==2&&(n<=24||n==28||n==30)';new=b'q==2&&(n==24||n==28||n==30)';assert src.count(old)==1
  f=tmp/'third.cc';f.write_bytes(src.replace(old,new));exe=tmp/'third'
  subprocess.run(['g++','-std=c++17','-O3',str(f),'-o',str(exe)],check=True)
  for t,d,n,max0 in [(7,ds[0],1527,30),(6,ds[1],5648,503)]:
   s=importlib.util.spec_from_file_location('source_board',d/'verify.py');g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
   previous=g.deny
   def allow222(q,n):return False if abs(q)==2 and n==22 else previous(q,n)
   g.deny=allow222;dirs=json.loads((d/'directions.json').read_text())
   rows=[];raw=0
   for i,ps in enumerate(g.gen(t)):
    raw+=1;table=g.board(*ps)
    if g.fast(table,dirs)=='check':rows.append((i,g.packet(table)))
   assert raw==n and len(rows)==max0
   output=subprocess.check_output([exe],input='\n'.join(r for i,r in rows)+'\n',text=True).splitlines();assert len(output)==len(rows)
   live=[];cnt=collections.Counter()
   for (i,row),value in zip(rows,output):
    s=value.split();key=s[0];cnt[key]+=1
    if key=='LIVE':
     L=int(row.split()[0]);assert len(s)==3 and len(s[2])==L*(L+1)//2 and set(s[2])<=set('0123')
     live.append(f'{i} {s[2]}\n')
    elif key=='NONE':assert len(s)==1
    else:assert key=='EMPTY'and len(s)==2 and int(s[1])>0
   hh=H(''.join(live).encode());print(t,raw,len(rows),dict(cnt),len(live),hh,flush=True)
   if t==7:assert not live and cnt=={'NONE':2,'EMPTY':28}
   else:assert len(live)==80 and hh=='b3885f901905f3eae9a9407b97bff777ed667266341a47bde6062cd025b48d1a'
if __name__=='__main__':main()
