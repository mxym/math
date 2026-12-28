from pathlib import Path
import argparse
def main():
 p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
 s=a.base.read_text()
 def change(old,new):
  nonlocal s
  assert s.count(old)==1;s=s.replace(old,new)
 change('if(ij+jold!=1)return false;','duo[3+ij]++;if(ij!=1)return false;')
 change('for(int i=0;i<4;i++)cerr<<attempts[i]', 'cerr<<"joint passes "<<duo[2]<<", probes "<<duo[0]<<" "<<duo[1]<<" "<<duo[3]<<" "<<duo[4]<<"\\n";assert(duo[0]==40 && duo[1]==56 && duo[3]==40 && duo[4]==16 && duo[2]==0);for(int i=0;i<4;i++)cerr<<attempts[i]')
 a.out.write_text(s)
if __name__=='__main__':main()
