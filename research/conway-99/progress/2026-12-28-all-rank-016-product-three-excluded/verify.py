"""Regenerate the e=2 joins and exhaust a complete neighborhood for each survivor."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
E1 = HERE.parent / '2026-12-28-all-rank-016-angle3-no-one-edge-026'


def sources():
    for name, digest in [
        ('verify.py', '5fd9c82eb539d04aef4eedab0568e1eb7ea55e69a1a9946d6c352ec20102a444'),
        ('fast.hpp', 'eb2546832deddaf0223c65d3b94399d00370a32eb94405244846ea5619204e91'),
        ('schur.hpp', '2ad144e73e285121ab9c6a5f3a8a1ff2a1553b27b4681ffd277bb9697868bad8'),
    ]:
        assert hashlib.sha256((E1 / name).read_bytes()).hexdigest() == digest, name
    lib = runpy.run_path(str(E1 / 'verify.py'))
    joins, body = lib['sources']()

    # Count contacts to a mask by bit sets. Include i itself for the
    # adjacency correction in the upper bound on common neighbors.
    def replace(source, old, new):
        assert source.count(old) == 1
        return source.replace(old, new)

    body = replace(body, 'U bl=0;for(U a=z;a;a&=a-1)bl|=ban[low(a)]; if(bl&z)continue;',
                   '''U bl=0,seen=z,twice=0,third=0;
 for(U a=z;a;a&=a-1){
    int i=low(a);bl|=ban[i];U a1=B[i];third|=twice&a1;twice|=seen&a1;seen|=a1;
 }
 if((bl&z)||third)continue;''')
    body = replace(body,
                   'for(int i=0;i<nn;i++)if(pc(B[i]&w)>2-int(w>>i&1)){good=false;break;}if(!good)continue;',
                   '''U a1=seen,a2=twice;
   for(U a=v;a;a&=a-1){
    int i=low(a);U y=B[i]|bit(i);if(y&a2){good=false;break;}a2|=a1&y;a1|=y;
   }
   if(!good)continue;''')
    return lib, joins, body


def build(tmp, here, lib, joins, body, driver):
    for name in ('fast.hpp', 'schur.hpp'):
        (tmp / name).write_bytes((E1 / name).read_bytes())
    lib['compile_tools'](tmp, here, [joins, body + driver])


def inputs(here):
    groups = {}
    for line in (here / 'groups.txt').read_text().splitlines():
        key, a, b, sha = line.split()
        assert key not in groups
        groups[key] = int(a), int(b), sha
    return groups


def run(tmp, key, group, args, width, tool='extend'):
    path = tmp / key
    cmd = [tmp / 'joins', *(path if item is None else item for item in args)]
    log = subprocess.check_output([str(x) for x in cmd], text=True)
    total, kept = map(int, re.search(r'solutions (\d+) survivor (\d+)', log).groups())
    data = path.read_bytes()
    assert 0 <= kept <= 5000000 and data.count(b'\n') == kept
    assert (total, kept, hashlib.sha256(data).hexdigest()) == group, key
    assert all(len(line.split()) == width for line in data.splitlines())
    del data
    with path.open('rb') as src:
        result = subprocess.run([str(tmp / tool)], stdin=src, capture_output=True)
    if result.returncode:
        raise RuntimeError((key, result.returncode, result.stdout, result.stderr))
    done, tried, nodes, fallback, retries = map(int, result.stdout.split())
    assert done == kept
    path.unlink()
    return key, total, kept, tried, nodes, fallback, retries


def work(args, groups, task):
    queue = sorted(groups, key=lambda k: -groups[k][1])
    if args.only:
        assert set(args.only) <= set(queue)
        queue = sorted(set(args.only))
    rows = []
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        jobs = [pool.submit(task, k) for k in queue]
        for job in as_completed(jobs):
            row = job.result()
            print(*row, flush=True)
            rows.append(row)
    assert sorted(r[0] for r in rows) == sorted(queue)
    print('PARTIAL' if args.only else 'VERIFIED', *(sum(row[i] for row in rows) for i in range(1, 7)))


def cli():
    if not __debug__:
        raise RuntimeError('run with Python assertions enabled')
    parser = argparse.ArgumentParser()
    parser.add_argument('-j', type=int, default=1)
    parser.add_argument('--only', nargs='+', help='test selected groups only')
    return parser.parse_args()


def main():
    args = cli()
    lib, joins, body = sources()
    triples, keys = lib['catalogue']()
    groups = inputs(HERE)
    assert set(groups) == {f'2-{i}-{j}-{r}' for i, j, r in keys}
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        build(tmp, HERE, lib, joins, body, (HERE / 'driver.cpp').read_text())

        def task(key):
            _, i, j, rev = map(int, key.split('-'))
            x, q, c = triples[i]
            assert x == 0
            return run(tmp, key, groups[key], [rev, *triples[j], 0, None, c, 2, q], 29)

        work(args, groups, task)


if __name__ == '__main__':
    main()
