"""Replay every small graph census and compare all three integer outputs."""
from pathlib import Path
import subprocess,sys
exe=str(Path(sys.argv[1] if len(sys.argv)>1 else './graph').resolve())
tab=[
 [(70,24,1),(306,25,1),(526,27,1),(391,29,1)],
 [(187,31,1),(997,32,1),(2204,35,1),(1989,37,1)],
 [(474,38,1),(3483,39,3),(9525,43,1),(10818,46,1)]]
for n,rr in enumerate(tab,7):
 for k,(nS,score,rem) in enumerate(rr):
  o=subprocess.check_output([exe,str(n),str(k)],text=True).strip()
  assert o==f'n{n} k{k} S {nS} UB(2B) {score} rem {rem}',o
  print(o,flush=True)
print('PASS all twelve finite graph layers')
