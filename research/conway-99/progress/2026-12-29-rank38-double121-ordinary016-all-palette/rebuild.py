from pathlib import Path
import runpy,tempfile,gzip,hashlib,subprocess,shutil,os,sys
D=Path(__file__).resolve().parent;R=D.parent;B=D/'build'
def named(n):return R/('2026-12-28-'+n)
M5=named('rank38-fourth-entry-exclusion');M1=named('rank38-double121-ordinary016-incompatible-small-angles');base=named('double121-real-rank-at-least-36');grid=named('rank38-double121-six-grids')
def sub(text,old,new):
 assert text.count(old)==1,(old,text.count(old));return text.replace(old,new)
def go():
 cxx=os.getenv('CXX','g++');runpy.run_path(str(M5/'verify.py'))['build'](B,base,grid,cxx)
 shutil.copyfile(M1/'direct.hpp',B/'direct.hpp');shutil.copyfile(D/'transfer.hpp',B/'transfer.hpp')
 for nm,source,bgt in [('stage1',M5/'solo.hpp',1200),('stage2',M1/'joint.hpp',10000)]:
  h=source.read_text();h=sub(h,'evals++;int known=0;','evals++;Transfer tr(M,fix,a);if(!tr.good)return false;int known=0;')
  h=sub(h,'const auto&x=X.cols[j];long long v=tt;','const auto&x=X.cols[j];if(!tr.outside(r,x.m,M))continue;long long v=tt;');h=sub(h,'for(int yy:M.q)if((yy&known)==f0)','for(int yy:tr.fo[h])if((yy&known)==f0)')
  (B/(nm+'.hpp')).write_text(h)
  s=(M5/'evaluate_weak.cpp').read_text().split('struct Weak {')[0];s=sub(s,'#include "solo.hpp"', '#include "transfer.hpp"\n#include "'+nm+'.hpp"\n#include "direct.hpp"')
  s=sub(s,'if(abs(jj[q])==1||abs(jj[q])>3)return;', 'if(abs(jj[q])>3)return; if(jj[q]==0 && ((gp|bn)&(63<<(6*q))))return;')
  s=sub(s,'if(!pj.ok(gp,bn,dc,wingq))return;', 'if(abs(jj[0])!=1 && abs(jj[1])!=1)return; if(!pj.ok(gp,bn,dc,wingq))return;')
  s=sub(s,'if(!local->X.cover(h))return 0;int p=0;','if(!local->X.cover(h))return 0;bool tested=false;int p=0;')
  s=sub(s,' if(!S.count(v)&&local->test(M,fix))S.insert(v);',' if(!tested){tested=true;if(directPrice(h,local->X.cols,180)>0)throw 0;} if(!S.count(v)&&local->test(M,fix,'+str(bgt)+'))S.insert(v);')
  if nm=='stage1':
   s+='''int main(){ini();for(int m=0;m<4096;m++)for(int i=0;i<12;i++)if(m>>i&1)sub[m][sn[m]++]=i;int k,w,x,m;ll u,v;while(cin>>k>>u>>v>>w>>x>>m){vector<V>F;int n;try{n=checksrc(make39(u,v,w,x),8,F,0);}catch(int z){n=z;}cout<<k<<" "<<u<<" "<<v<<" "<<w<<" "<<x<<" "<<m<<" "<<n;for(auto f:F)cout<<" "<<abs(f.j1)<<":"<<abs(f.j2);cout<<"\\n"<<flush;}}'''
  else:
   end=(M1/'signmain.inc').read_text().replace('#include "direct.hpp"','');end=sub(end,'int n=checksrc(a,8,F,0);','int n;try{n=checksrc(a,8,F,0);}catch(int z){n=z;}');s+=end
  (B/(nm+'.cpp')).write_text(s);subprocess.run([cxx,'-O3','-std=c++17','-I',str(base),str(B/(nm+'.cpp')),'-o',str(B/nm)],check=True)
def atlas():
 sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 for src,dst,inp,argv in [('atlas','a',None,()),('wires','w','a',('save',)),('canon','c','w',('save',)),('screen','s','c',()),('active','r','c',())]:
  if not (B/dst).exists():
   with open(B/(dst+'.tmp'),'wb')as fout,open((B/inp)if inp else os.devnull,'rb')as fin:subprocess.run([str(B/src),*argv],stdin=fin,stdout=fout,check=True)
   (B/(dst+'.tmp')).replace(B/dst)
  print(dst,(B/dst).stat().st_size,flush=True)
 for nm,v in [('a','fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567'),('w','6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'),('c','73bacd5c762b9b1a107242468f741b68195d44573da604754036485c412cd90f'),('r','7c87dc6f102c1e046bbf4d4e62088979c219ab5080e0757348864db791d6545a')]:assert sha(B/nm)==v
 n,digest=runpy.run_path(str(M5/'domain.py'))['filter_panels'](B/'r',B/'s',B/'eligible',base/'rnk.py');assert(n,digest)==(1022407,'f6a7092453d66c85f38ff03f9c7839b33d9ce20939c4e4eaf5ba132f5caec80b');print('domain exact',n,digest,flush=True)
if __name__=='__main__':B.mkdir(exist_ok=True);go();atlas()
