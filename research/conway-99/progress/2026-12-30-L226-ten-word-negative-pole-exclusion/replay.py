from pathlib import Path
import tempfile,subprocess,sys,os,base64,gzip,hashlib
D=Path(__file__).resolve().parent
def main():
 with tempfile.TemporaryDirectory()as d:
  T=Path(d)
  def run(cmd,src=None,dst=None):
   with open(T/src if src else os.devnull,'rb')as f,open(T/dst if dst else os.devnull,'wb')as g:
    subprocess.run(list(map(str,cmd)),stdin=f,stdout=g,cwd=T,check=True)
  def check(name,n):assert len((T/name).read_bytes().splitlines())==n,name
  def unpack(prefix,name,num):
   data=b''.join(base64.b64decode(''.join(x.read_text().split()),validate=True)for x in sorted(D.glob(prefix+'.*.b64')))
   (T/name).write_bytes(gzip.decompress(data));check(name,num)
   print(prefix,'gzip',hashlib.sha256(data).hexdigest(),flush=True)
  unpack('tariff','cert',8584)
  if '--base' not in sys.argv:unpack('tariff2','cert2',33)
  for tool in ('near','outer'):run([os.environ.get('CXX','g++'),'-std=c++17','-O3',D/(tool+'.cpp'),'-o',tool])
  run([sys.executable,'-IB',D/'profiles.py'],dst='pole.rows');check('pole.rows',204)
  run(['./near'],'pole.rows','pole.near');check('pole.near',73684)
  run([sys.executable,'-IB',D/'dedup.py'],dst='uniq');check('uniq',16864)
  run(['./outer'],'uniq','tail');check('tail',8584)
  run(['./outer','cert'],'tail','secondary');check('secondary',66)
  if '--base' in sys.argv:return
  subprocess.run([sys.executable,'-IB',str(D/'second.py')],check=True,cwd=T)
  print('PASS 204/73684/16864/8584/66/0')
if __name__=='__main__':main()
