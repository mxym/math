"""Zhang, Yongxian. Reconstruct, compile, and replay every physical board."""
from pathlib import Path
from hashlib import sha256
import argparse, concurrent.futures, subprocess, tempfile
import runpy
p=argparse.ArgumentParser()
p.add_argument('--jobs',default=1,type=int,choices=range(1,5))
p.add_argument('--simple',action='store_true',help='use checked signed exact division directly')
u=p.parse_args()
here=Path(__file__).resolve().parent
data=runpy.run_path(str(here/'supports.py'))['write']().encode('ascii')
def sha(x):return sha256(x).hexdigest()
assert sha(data)=='0444f369db571e4b0b9b24aae36b67ef27971d237c1f20821b2c719b872a9026'
SH=['1626fb2ac576f85c31db4fff2c61fd8cfc84a6cd6f5d15f92e9406b3c75c3668','15f89fe27bd675369286e8eca9d600ca7f1ef09833363e9af1c15af3e2cf59d8','06c7a50f30e51d2b55f9195c2bc87942586d45de7437fbb6be491cdb8672426b','42011729e0548163bf868834a0d3a490d05533dd260af09d6cecc4c9ab8be58a']
ex=[[0,3390,1699,131711,74071,57640,2460627,429353,3,3648513,922405,944],[1,18141,9100,503928,166913,337015,11168704,564673,8,17938810,2939986,4164],[2,18141,9100,503928,224183,279745,9562235,724250,8,16099496,2672097,3615],[3,11106,5570,410034,183374,226660,11588623,1122430,7,14015957,3058437,4379]]
assert sum(line[3] for line in ex)==1549601
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'verify'
    subprocess.run(['c++','-std=c++17','-O3',*(['-DSIMPLE'] if u.simple else []),str(here/'fast.cpp'),'-o',str(exe)],check=True)
    def run(i):
        out=subprocess.run([str(exe),str(i)],input=data,capture_output=True,check=True)
        vals=list(map(int,out.stderr.split()));assert vals==ex[i] and vals[4]+vals[5]==vals[3]
        assert sha(out.stdout)==SH[i]
        print('PASS',*vals,flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=u.jobs) as pool:list(pool.map(run,range(4)))
print('PASS all four real orbits; 1,549,601 mother boards; zero completions')
