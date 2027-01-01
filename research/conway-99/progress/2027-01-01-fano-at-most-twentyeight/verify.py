"""Raw 5-axis cover, in two pieces. A limit return is never an exclusion."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys
if not __debug__:raise RuntimeError("use assertions")
p=Path(__file__).resolve().parent
with TemporaryDirectory() as work:
    w=Path(work)
    data=w/'domain'
    with data.open('wb') as out:
        r=run([sys.executable,'-IBu',p/'generate.py'],stdout=out,stderr=-1,check=True)
    labels=[list(map(int,line.split()[1:]))for line in r.stderr.decode().splitlines()if line.startswith('sum ')]
    assert labels==[[5,1,15188],[5,2,70072],[5,3,77830],[6,3,13476],[6,4,5515]]
    rows=data.read_bytes().splitlines(True)
    assert len(rows)==182081
    run(['g++','-O3','-std=c++17',p/'check.cpp','-o',w/'check'],check=True)
    for group in [rows[:163090],rows[163090:]]:
        result=run([w/'check'],input=b''.join(group),stdout=-1,check=True)
        assert result.stdout.split()[:2]==[b'PASS',str(len(group)).encode()]
        print(result.stdout.decode(),end='',flush=True)
run([sys.executable,'-IBu',p/'counts.py'],check=True)

