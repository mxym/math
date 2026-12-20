from pathlib import Path
import subprocess as s,sys,tempfile
P=Path(__file__).resolve().parent
rows=(P/'epath8.in').read_text().splitlines()
orders=['012','120','021','012','120','021']
with tempfile.TemporaryDirectory() as d:
    exe=str(Path(d)/'join')
    s.run(['g++','-std=c++17','-O3',str(P/'join.cpp'),'-o',exe],check=True)
    for i in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(6)):
        o=s.check_output([exe,'2','0',orders[i],'1'],input=rows[i]+'\n',text=True).strip()
        assert o.startswith('NO ') and ' Z: ' in o
        z=o.split(' Z: ')[1].split(' ranks')[0].split()
        assert int(z[0])>0 and z[2]=='0' and int(z[1])==(5 if i in (1,2) else 0)
        print(i,orders[i],o,flush=True)
