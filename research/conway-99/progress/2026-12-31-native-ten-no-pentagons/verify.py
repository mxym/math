from pathlib import Path
import json,runpy
P=Path(__file__).resolve().parent
def main():
 Q=runpy.run_path(str(P/'join.py'))['work']();m=runpy.run_path(str(P/'model.py'));R,cols=m['data'](Q)
 z=json.loads((P/'price.json').read_bytes());assert len({i for i,a in z})==len(z) and all(type(i)==type(a)==int and 0<=i<len(R)and a!=0 for i,a in z)
 rhs=sum(R[i][2]*a for i,a in z);assert rhs<0
 W=[(R[i][0],R[i][1],a)for i,a in z];j=0;mincol=None
 for b,t in cols():
  val=sum(a*m['colval'](k,h,b,t)for k,h,a in W);assert val>=0;j+=1;mincol=val if mincol is None else min(val,mincol)
 assert j==4814 and len(z)==184 and rhs==-1574
 print('PASS final actual 77-block account:',j,'columns,',len(z),'signed equality terms, minimum column',mincol,'RHS',rhs)
if __name__=='__main__':main()
