from pathlib import Path
from tempfile import TemporaryDirectory
import sys,subprocess
P=Path(__file__).resolve().parent
with TemporaryDirectory() as td:
 c=Path(td)/'flip';subprocess.run(['g++','-std=c++17','-O3',str(P/'flipall.cpp'),'-o',str(c)],check=True)
 inp=subprocess.check_output([sys.executable,'-IB',str(P/'fchart.py')])
 rows=subprocess.check_output([c,'1','2','3','4','5','6'],input=inp).decode().splitlines()
 assert [tuple(map(int,r.split()[1:6]))for r in rows]==[(1,1,0,0,0),(2,48,0,0,0),(3,1128,0,0,0),(4,17296,8,0,0),(5,194580,19540,0,0),(6,1712304,659592,48,0)]
 assert all(r.startswith('TOTAL ')for r in rows)and int(rows[-1].split()[-1])==120756736
 for r in rows:print(r)
 print('PASS every Fano needs seven different unavoidable absolute-three directions at D=98')
