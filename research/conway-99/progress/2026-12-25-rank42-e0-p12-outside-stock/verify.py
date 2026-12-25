"""Full clean replay with the 5196 support directory and the both-optional proof directory."""
import argparse,hashlib,os,runpy,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
src=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('boards',type=Path);ap.add_argument('predecessor',type=Path);args=ap.parse_args()
 bd=args.boards.resolve();prev=args.predecessor.resolve()
 assert sha(prev/'prepare.py')=='a7cd8e930ee1072b0ec559cfd9ac4d570dbb45b8d64f7f0e38b3d988d36a1b00'
 assert sha(prev/'excluded-ids.txt')=='9c477550f0bceabd3f42b401bbe9ad8b2ef78ebecf5368ff3b9561e8a310982c'
 prep=runpy.run_path(str(prev/'prepare.py'));parts=prep['read'](bd/'block22.in',prep['I0']);boards=prep['read'](bd/'boards.txt',prep['I1']);bad=set(map(int,(prev/'excluded-ids.txt').read_text().split()));P={i:a for i,*a in parts[1:]}
 assert len(boards)==5196 and len(bad)==759
 with TemporaryDirectory() as tmp:
  t=Path(tmp);os.chdir(t)
  with open('pair45boards','w')as f:
   print(4437,file=f)
   for i,(key,*row)in enumerate(boards):
    if i not in bad:print(*prep['mat'](key,row,P),file=f)
  assert sha(t/'pair45boards')=='3b0d5494cba39f8dbf387fa83860e59b1769a19aade4f640ed3b363003d34c0b'
  for a in ('cores','transport'):subprocess.run(['c++','-O3','-std=c++17',str(src/(a+'.cpp')),'-o',str(t/a)],check=True)
  with open('hist.dat','w')as o:r=subprocess.run([t/'cores','4437','1','0','12'],check=True,stdout=o,stderr=subprocess.PIPE)
  assert r.stderr.decode().splitlines()[-1]=='FINAL 4247 8494 1 484 72148036 7069540 1'
  h=(t/'hist.dat').read_text().splitlines();assert h[0]=='1435920608 8494 484 7069540' and len(h)==489
  print('5196 -> 4437 -> 4247 one-sided records, one nine-site shape, 8494 named records and 488 exact one-sided word histograms.',flush=True)
  runpy.run_path(str(src/'inventory.py'));r=subprocess.run([t/'transport'],check=True,capture_output=True)
  expected=['0 17318364 7069540 24','1 17040552 7002076 24','2 34081104 7002076 24','3 34076112 7001004 24','overlap 11 39120','overlap 12 957264','overlap 13 10505128','overlap 14 16953152','overlap 15 5621448']
  assert r.stdout.decode().splitlines()==expected
  print('90-site stocks 416 -> 384 -> 24. Named ordered pairs 72148036 -> 7069540 -> 7002076 -> 7001004. PASS; not a whole sublayer exclusion.')
if __name__=='__main__':main()
