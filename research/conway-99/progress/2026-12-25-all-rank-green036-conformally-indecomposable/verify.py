from pathlib import Path
import sys,os,subprocess,tempfile,shutil
here=Path(__file__).resolve().parent;old=Path(sys.argv[1]).resolve()
def run(*argv):subprocess.run(argv,check=True)
with tempfile.TemporaryDirectory()as wd:
 os.chdir(wd);t=Path(wd)
 run(sys.executable,'-B',old/'profiles.py')
 run('c++','-std=c++17','-O2',here/'middle.cc','-o',t/'middle')
 for k,offset,expect in ((7,7,0),(8,1,0),(7,0,94)):
  run(t/'middle','charts.txt','survivors',str(k),str(offset))
  assert len((t/'survivors').read_text().splitlines())==expect
 run('c++','-std=c++17','-O2',here/'list7.cc','-o',t/'list')
 run(t/'list','charts.txt','survivors2')
 assert (t/'survivors2').read_bytes()==(t/'survivors').read_bytes()
 assert len((t/'splits.txt').read_text().splitlines())==128
 # Only the restored-table prefix is used; the old nine-plus-nine suffix does not apply here.
 src=(old/'profiles.py').read_text()
 assert '# Charge whole fixed f once.' in src
 (t/'restore.py').write_text(src.split('# Charge whole fixed f once.')[0])
 run(sys.executable,'-B',t/'restore.py')
 run(sys.executable,'-B',here/'screens.py')
 run(sys.executable,'-B',here/'fcore.py')
 run(sys.executable,'-B',here/'pay.py')
