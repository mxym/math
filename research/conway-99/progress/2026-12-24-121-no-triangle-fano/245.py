from pathlib import Path
import sys,subprocess,hashlib,json
from collections import Counter
# Arguments are exact copies of the two existing complete named-kernel generators.
fp=Path(sys.argv[1]);jp=Path(sys.argv[2]);base=fp.read_text()
needle='for A in [(3,3,5),(3,4,4)]:'
assert base.count(needle)==1
pr=subprocess.run([sys.executable,'-I','-c',base.replace(needle,'for A in [(2,4,5)]:')],capture_output=True,check=True)
cnt=Counter();rows=0
for line in pr.stdout.splitlines():
 b=json.loads(line);assert b[0]==[2,4,5];cnt[(tuple(b[1]),'g')]+=1;cnt[(tuple(b[1]),'F')]+=len(b[-1]);rows+=1
assert cnt=={((1,1,0),'g'):48,((1,1,0),'F'):3648,((1,1,1),'g'):32,((1,1,1),'F'):8192}
ok=subprocess.run(['node',str(jp)],input=pr.stdout,capture_output=True,check=True)
assert ok.stdout==b''
print('PASS all',rows,'245 signed-dark assignments,',sum(cnt[k]for k in cnt if k[1]=='F'),'Fano matrices, ZERO complete named diagram')
