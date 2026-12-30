import collections,concurrent.futures,pathlib,subprocess,sys,tempfile
import verify as v
def main():
 jobs=int(sys.argv[1]) if len(sys.argv)>1 else 1; assert 1<=jobs<=16
 with tempfile.TemporaryDirectory() as d:
  exe=str(pathlib.Path(d)/'triples');subprocess.run(['c++','-O2','-std=c++17',str(v.here/'third.cc'),'-o',exe],check=True)
  for t,excluded,wanted in [(2,4132,8),(3,221,16)]:
   keep=set(v.bank[str(t)]['open']);rs={j:r for j,r in enumerate(v.parents(t)) if j in keep}
   def calc(j):
    S,N,G=v.board(rs[j]);L=len(N);inp=' '.join(map(str,[L,*(z for row in G for z in row),*(z for n,row in zip(N,S) for z in(n,*row))]))+'\n'
    rep=subprocess.run([exe],input=inp,text=True,capture_output=True,check=True).stdout.split()
    assert rep[0] in ('LIVE','EMPTY') and ((rep[0]=='EMPTY')==(j==excluded))
    if rep[0]=='EMPTY':assert rep==['EMPTY','32']
    else:assert len(rep)==3 and len(rep[2])==L*(L+1)//2 and set(rep[2])<=set('123')
    return j,rep[0]
   with concurrent.futures.ThreadPoolExecutor(jobs) as ex: res=dict(ex.map(calc,sorted(keep)))
   live=sorted(i for i,z in res.items() if z=='LIVE');assert len(live)==wanted
   print('PASS complete triple tail',t,len(keep),'->',len(live),live,flush=True)
if __name__=='__main__': main()
