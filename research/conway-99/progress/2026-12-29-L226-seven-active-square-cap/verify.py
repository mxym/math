from pathlib import Path
import os,subprocess,sys
here=Path(__file__).resolve().parent
part="6 5,1 4,2 4,1,1 3,3 3,2,1 3,1,1,1 2,2,2 2,2,1,1 2,1,1,1,1 1,1,1,1,1,1".split()
for t in (sys.argv[1:] or part):
 assert t in part
 subprocess.run([sys.executable,"-IB",str(here/"check_partition.py"),t],check=True)
print("PASS",len(sys.argv[1:] or part),"partitions")
