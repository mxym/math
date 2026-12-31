from pathlib import Path
import os,sys,tempfile
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from verify35bits import basework
from allt import tail
with tempfile.TemporaryDirectory() as d:
    os.chdir(d);H=basework();tail(H)
print("PASS: every two-edge matching endpoint sees at least three near shore leaves",flush=True)
