from pathlib import Path
import os,sys,base64,zipfile,hashlib,subprocess,io,tempfile
base=Path(__file__).resolve().parent
def h(x):return hashlib.sha256(x).hexdigest()
files=[('certificate-01.b64', '6b2cfa6c50e3a7ae087297b3deb6769fafa5eee4dbff7814edb4f0fcfa735b52'), ('certificate-02.b64', '19a8d1914041c71e0f65a3a13894162abe616a5e9ebe9880893479426ef599f5'), ('certificate-03.b64', '3a22b21670ef79886dcb55a5e47a53a962c00c851026a3d787b7c4610739799f'), ('certificate-04.b64', 'c6de79d1b6c8be322e99b5c5da67c5909c1f331f18e7407ac4e7076992e41460'), ('certificate-05.b64', 'd5b91a64a07f1e958033540bb355935f0ad48e6cc06085e20b29bd7bd1595aac'), ('certificate-06.b64', '7ebc7e63e7836501ef433a879d059424ea62df9ce43c5c978f6427774bcb32d6'), ('certificate-07.b64', '8a4a2121064f84d24b1254257a4a18fbb534f86de43554b31e663952000d1114')]
expected='dda91bf16bfa16a0faa7e266aad996f51429a01aeb93701aed449761c23d66f5'
with tempfile.TemporaryDirectory() as td:
 dest=Path(td)
 s=(base/'sources.txt').read_bytes();assert h(s)=='1fc7fa8c971d2d3656bdd630c4dab8100f24f8535853420a399fc950bf75aa81'
 for chunk in s.decode().split('@@@ SOURCE ')[1:]:
  name,code=chunk.split('\n',1);assert Path(name).name==name;(dest/name).write_text(code)
 buf=bytearray()
 for name,sha in files:
  raw=(base/name).read_bytes();assert h(raw)==sha;buf.extend(base64.b64decode(b''.join(raw.split()),validate=True))
 assert h(buf)==expected
 with zipfile.ZipFile(io.BytesIO(buf)) as z:
  assert set(z.namelist())=={'separators.jsonl.gz','mass-prices.jsonl.gz'}|{'low444-trim-%d.lrat.gz'%i for i in range(4)}
  for name in z.namelist():(dest/name).write_bytes(z.read(name))
 subprocess.run(['sh',str(dest/'run.sh')],check=True,cwd=dest,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'})
