"""Independent exhaustive subset clique maximum on the recorded 343 *nonempty* high panels. Rebuild prior full source restrictions; not a replacement for full-domain verification."""
from pathlib import Path
from collections import Counter
import runpy,sys,tempfile,subprocess,argparse,hashlib,os
H=Path(__file__).resolve().parent
def main():
 a=argparse.ArgumentParser();a.add_argument('--base',type=Path,default=H.parent/'2026-12-28-double121-real-rank-at-least-36');a.add_argument('--grid',type=Path,default=H.parent/'2026-12-28-rank38-double121-six-grids');a.add_argument('--write',type=Path);a=a.parse_args()
 vals=[tuple(map(int,l.split()))for l in (H/'possible.tsv').read_text().splitlines()]
 with tempfile.TemporaryDirectory()as tmp:
  t=Path(tmp);cxx=os.environ.get('CXX','g++');runpy.run_path(str(H/'verify.py'))['build'](t,a.base.resolve(),a.grid.resolve(),cxx)
  pr,mark,_=(t/'evaluate_weak.cpp').read_text().partition('struct Weak {');assert mark
  (t/'subsets.cpp').write_text(pr+'''
int main(){ini();for(int m=0;m<4096;m++)for(int i=0;i<12;i++)if(m>>i&1)sub[m][sn[m]++]=i;
int k,w,x,m;ll u,v;while(cin>>k>>u>>v>>w>>x>>m){vector<V>F;auto a=make39(u,v,w,x);int n=checksrc(a,8,F,0);if(n<0||n>16)return 6;
unsigned bad[16]{};for(int i=0;i<n;i++)for(int j=0;j<i;j++){int U=F[i].um&F[j].um,VV=F[i].vm&F[j].vm;
bool permitted=(!U&&!VV)||(pop(U)==1&&pop(VV)==1&&(a[3+ind(U)]>>(15+ind(VV))&1));if(!permitted)bad[i]|=1u<<j;}
int best=0;unsigned witness=0;for(unsigned S=1;S<(1u<<n);S++){bool ok=true;for(int i=0;i<n;i++)if((S>>i&1)&&(bad[i]&S)){ok=false;break;}if(ok&&pop(S)>best){best=pop(S);witness=S;}}
cout<<k<<" "<<u<<" "<<v<<" "<<w<<" "<<x<<" "<<m<<" "<<n<<" "<<best<<" "<<witness<<"\\n";}}
''')
  subprocess.run([cxx,'-O3','-std=c++17','-I',str(a.base.resolve()),t/'subsets.cpp','-o',t/'subsets'],check=True)
  data=subprocess.run([t/'subsets'],input=''.join(' '.join(map(str,r[:6]))+'\n'for r in vals).encode(),capture_output=True,check=True).stdout
 S=[tuple(map(int,l.split()))for l in data.splitlines()];assert len(S)==len(vals)==343
 for r,z in zip(vals,S):assert r[:7]==z[:7] and 1<=z[7]<=z[6]<=13 and z[7]<=4 and z[8].bit_count()==z[7]
 if a.write:a.write.write_bytes(data)
 elif (H/'clique_max.tsv').exists():assert (H/'clique_max.tsv').read_bytes()==data
 print('PASS 343 direct subset-replays; all maxima',dict(sorted(Counter(z[7]for z in S).items())),'among raw>=5',dict(sorted(Counter(z[7]for z in S if z[6]>=5).items())),'SHA',hashlib.sha256(data).hexdigest(),flush=True)
if __name__=='__main__':main()
