"""Check both source orbits, regenerate joins, and close every chosen neighborhood."""
import argparse
import concurrent.futures
import hashlib
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / '2026-12-28-all-rank-016-angle3-no-three-edge-026'
ANCHOR = HERE.parent / '2026-12-25-all-rank-016-angle3-double-root/verify.py'


def pinned(path, sha):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == sha, path


def catalogue():
    pinned(ANCHOR, '442bab740c059376e4e7bfa219402f273497ef7836365a6bb92dc8af4abe9c8b')
    lib = runpy.run_path(str(ANCHOR))
    a = lib['deck']()
    triples = lib['cconfigs'](a)
    assert len(triples) == 22 and all(p[0] == 0 for p in triples)

    def degree(p):
        return (a[p[2]] & lib['bm'](p)).bit_count()

    def inside(p):
        return (a[p[0]] & a[p[1]]).bit_count()

    keys = set()
    for i, p in enumerate(triples):
        d = degree(p)
        assert d in (1, 2)
        for j in range(i, len(triples)):
            q = triples[j]
            if d == degree(q) and inside(p) + inside(q) - (d == 2) <= 2:
                for rev in range(d):
                    keys.add((i, j, rev))
    assert len(keys) == 33
    return triples, keys


def sources():
    pinned(PARENT / 'verify.py', '2ac3eb3c44d37c81fae63efb2939f767ef91e5387e7efa4f6e88df34a2240271')
    pinned(PARENT / 'driver.cpp', 'd67ca572416cf4610c5826dc5fc4e6412a244e220b8d6b051230e65ecd2483db')
    lib = runpy.run_path(str(PARENT / 'verify.py'))
    joins, body = lib['generate']()
    adapt = lib['adapt']
    joins = adapt(joins, [
        ('size()>63', 'size()>64', 1), ('dom >63', 'dom >64', 1),
        ('(1ULL<<d[i].size())-1', '(d[i].size()==64 ? ~U(0) : (1ULL<<d[i].size())-1)', 1),
        ('maxout=50000', 'maxout=5000000', 1),
    ])
    # The same exterior pair can occur twice on a nonedge. Give it two
    # consecutive slots and take the earlier slot first in the emitted subset.
    body = body[:body.index('namespace ag {')]
    mark = 'namespace gr {using namespace std;using sl::U;'
    body = adapt(body, [
        ('if(z>>r&1)cand.push_back(z);',
         'if(z>>r&1){cand.push_back(z);if(pc(z)==2&&!(B[low(z)]&z))cand.push_back(z);}', 1),
        ('vector<int>s=selected;sort(s.begin(),s.end());',
         'vector<int>s=selected;for(int k:s)if(k&&cand[k]==cand[k-1]&&!in[k-1])return;'
         'sort(s.begin(),s.end());', 1),
        (mark, '#include "fast.hpp"\n' + mark, 1),
        ('int root,const A&base)', 'int root,const A&base,const fast::Match&ff,const fast::Match&gg)', 1),
        ('for(U z:base)if(!(z>>r&1)){', '''bool goodF[129],goodG[129];for(int i=0;i<129;i++){goodF[i]=ff.fit(ff.F->w[i]);goodG[i]=gg.fit(gg.F->w[i]);}
 for(U z:base)if(!(z>>r&1)){
  int f=ff.F->id(z),g=gg.F->id(z);if(!goodF[f]||!goodG[g])continue;
  U illegal=(f>64?ff.H:0)|(g>64?gg.H:0);
  if(illegal&z)continue;''', 1),
        ('if(bl&v)continue;', 'if((bl|illegal)&v)continue;', 1),
    ])
    return joins, body


def compile_tools(tmp, here, programs):
    for name, source in zip(('joins', 'extend'), programs):
        src = tmp / (name + '.cpp')
        src.write_text(source)
        subprocess.run([os.environ.get('CXX', 'c++'), '-std=c++17', '-O3', '-march=native',
                        '-I' + str(here), str(src), '-o', str(tmp / name)], check=True)


def records(here, edge, keys):
    groups = {}
    for row in (here / 'groups.txt').read_text().splitlines():
        k, n, m, sha = row.split()
        assert k not in groups
        groups[k] = (int(n), int(m), sha)
    choices = {}
    for row in (here / 'choices.txt').read_text().splitlines():
        k, *rest = row.split()
        assert k not in choices
        choices[k] = ' '.join(rest) + '\n'
    assert groups.keys() == choices.keys() == {f'{edge}-{i}-{j}-{r}' for i, j, r in keys}
    return groups, choices


def check(tmp, key, group, choices, triples):
    edge, i, j, rev = map(int, key.split('-'))
    a, q, c = triples[i]
    assert a == 0
    path = tmp / key
    command = [tmp / 'joins', rev, *triples[j], 0, path, c, edge, q]
    log = subprocess.check_output(list(map(str, command)), text=True)
    total, kept = map(int, re.search(r'solutions (\d+) survivor (\d+)', log).groups())
    assert 0 <= kept <= 5000000
    data = path.read_bytes()
    assert data.count(b'\n') == kept
    assert group == (total, kept, hashlib.sha256(data).hexdigest()), key
    route = tmp / (key + '.txt')
    route.write_text(choices)
    with path.open('rb') as boards:
        report = subprocess.check_output([tmp / 'extend', route], stdin=boards)
    checked, neighborhoods, tried = map(int, report.split())
    assert checked == kept
    return key, total, kept, neighborhoods, tried


def replay(here, edge, programs, workers, only=None):
    triples, keys = catalogue()
    groups, choices = records(here, edge, keys)
    queue = sorted(groups, key=lambda k: -groups[k][1])
    if only:
        assert only in groups
        queue = [only]
    results = []
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        compile_tools(tmp, here, programs)
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            jobs = [pool.submit(check, tmp, k, groups[k], choices[k], triples) for k in queue]
            for job in concurrent.futures.as_completed(jobs):
                row = job.result()
                print(*row, flush=True)
                results.append(row)
    assert sorted(row[0] for row in results) == sorted(queue)
    print('PARTIAL' if only else 'VERIFIED', *(sum(row[i] for row in results) for i in range(1, 5)))


def main():
    if not __debug__:
        raise RuntimeError('run with Python assertions enabled')
    cli = argparse.ArgumentParser()
    cli.add_argument('-j', type=int, default=1)
    cli.add_argument('--only', help='smoke test a single key')
    args = cli.parse_args()
    joins, body = sources()
    replay(HERE, 1, (joins, body + (HERE / 'driver.cpp').read_text()), args.j, args.only)


if __name__ == '__main__':
    main()
