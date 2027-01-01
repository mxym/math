"""Independent conclusion guard for the general ordinary-pencil theorem."""
from pathlib import Path
import subprocess,sys,re
p=Path(__file__).resolve().parent
def validate(s):
 r=s.strip().splitlines()
 assert r.count('General five-fold tuples not excluded by final ordinary edges: 0')==1
 assert sum(l.startswith('General five-fold tuples not excluded by final ordinary edges:')for l in r)==1
 assert r[-1]=='All rank-38 palettes: at most four common light neighbours of a genuine heavy pair. PASS'
 A=[(int(n),int(u))for l in r if (m:=re.fullmatch(r'receipts ([0-9]+) checked; ([0-9]+) survive; nodes [0-9]+ total treeNodes [0-9]+ limits [0-9]+',l))for n,u in [m.groups()]]
 E=[(int(n),int(u))for l in r if (m:=re.fullmatch(r'edges ([0-9]+) checked; ([0-9]+) survive; nodes [0-9]+ total treeNodes [0-9]+ limits [0-9]+',l))for n,u in [m.groups()]]
 assert len(A)==3 and E==[(A[-1][1],0)],(A,E)
 print('Every unrestricted candidate surviving the physical companion test, not a filtered list of paired-heavy candidates, was retested by general edge branching: zero. All-palette ordinary light degree at most four. PASS')
if __name__=='__main__':
 if len(sys.argv)>1:
  assert sys.argv[1:]==['--check-transcript'];validate((p/'replay.txt').read_text())
 else:
  s=subprocess.check_output([sys.executable,'-IBu',str(p/'verify.py')],text=True);print(s,end='');validate(s)
