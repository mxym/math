"""Regenerate each two-deck graph, then certify all surviving neighborhoods."""
import hashlib
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
UP = HERE.parent / '2026-12-28-all-rank-016-product-three-excluded'


def tools():
    for fn, sha in [
        ('verify.py', '182adae6b0435caf1a423f1dbea013aa678799e05fc009a69607270080311fe2'),
        ('driver.cpp', '3886757b625cbcdcd533a920e9846dacd8f6f8356bf4c15bb200d5a1c6591a70'),
        ('jump.hpp', '1c1ace261104799d692a6df0082e0dd12bfeab6245fccb5e609a6cfd38d4646a'),
    ]:
        assert hashlib.sha256((UP / fn).read_bytes()).hexdigest() == sha
    return runpy.run_path(str(UP / 'verify.py'))


def shift(s, changes):
    for old, new in changes:
        assert old in s, old
        s = s.replace(old, new)
    return s


def join_program(lib):
    # Start with the completely labeled 29-vertex join, using independent
    # argument tuples for the two maps of the common vertices.
    e3 = runpy.run_path(str(lib['PARENT'] / 'verify.py'))
    text = e3['read'](e3['JOINS'], 'a5898eb9b3cf44f40fca4f02c144aa00f82b9f497e8009c3f1fd5aede0d847e5')
    text = shift(text, [
        ('int r,int offset', 'int r,int t,int offset'), ('x[r]=2;', 'x[r]=2;x[t]=3;'),
        ('i!=r)x', 'i!=r&&i!=t)x'), ('int rev,int pa,int pb,int r', 'int *arg'),
        ('Cmask=7', 'Cmask=15'),
    ])
    text = text[:text.index(' int a=0,b0=3;')] + '''
 hsum=16-2*(2+arg[8])+2*arg[9];
 adddeck(tr(arg[0],arg[1],arg[2],arg[3],4),0);
 adddeck(tr(arg[4],arg[5],arg[6],arg[7],16),1);
''' + text[text.index(' for(int v=3;'):]
    # Board size, private size, four common bits, 12 private sites per
    # source, and 71 unknown sites. The deck bijection size stays 1820.
    text = shift(text, [
        ('29', '28'), ('26', '24'), ('int v=3;', 'int v=4;'), ('k=v-3;', 'k=v-4;'),
        ('c<3;', 'c<4;'), ('int j=3;', 'int j=4;'), ('a^b)&7', 'a^b)&15'),
        ('f<13', 'f<12'), ('s*13', 's*12'), ('ii+3', 'ii+4'), ('j<3;j++', 'j<4;j++'),
        ('70)', '71)'), ('maxout=50000', 'maxout=5000000'),
    ])
    text = text[:text.index('if(argc<9)')] + '''
 if(argc!=12)return 1;
 int arg[10];for(int i=0;i<10;i++)arg[i]=atoi(argv[1+i]);
 make(arg);output.open(argv[11]);
''' + text[text.index('mkmap();mkwords();'):]
    return shift(text, [
        ('size()>63', 'size()>64'), ('dom >63', 'dom >64'),
        ('(1ULL<<d[i].size())-1', '(d[i].size()==64?~U(0):(1ULL<<d[i].size())-1)'),
    ])


def smaller(text):
    return re.sub(r'(?<![0-9])29(?![0-9])', '28', text)


def programs(e1, body, n):
    assert n in (7, 8)
    h = smaller((e1 / 'fast.hpp').read_text())
    h = shift(h, [
        ('3 common positions, local indices 3..15 shifted by 13',
         '4 common positions, local indices 4..15 shifted by 12'),
        ('>> 13 & ~7ULL', '>> 12 & ~15ULL'), ('v & 7', 'v & 15'),
        ('[2][8], out', '[2][16], out'), ('z & 7', 'z & 15'),
        ('k < 8; k++', 'k < 16; k++'), ('i < 7; i++', 'i < LINK; i++'),
    ])
    s = smaller((e1 / 'schur.hpp').read_text())
    s = shift(s, [('36', '(28+LINK)'), ('[7]', '[LINK]'), ('< 7;', '< LINK;')])
    b = shift(smaller(body), [
        ('CP=7,FP=507,FM=4|(127<<9),GP=3|(63<<16),GM=4|(127<<22)',
         'CP=15,FP=1011,FM=12|(63<<10),GP=3|(63<<16),GM=12|(63<<22)'),
        ('((f^g)&7)', '((f^g)&15)'), ('array<U,7>', 'array<U,LINK>'),
        ('i<7;i++', 'i<LINK;i++'), ('size()==7)', 'size()==LINK)'), ('d>7-', 'd>LINK-'),
        ('v<128;', 'v<(1<<LINK);'), ('nn=36, cc=63', 'nn=28+LINK, cc=71-LINK'),
        ('B.size()==36', 'B.size()==nn'), ('idx.size()==63', 'idx.size()==cc'),
        ('must[63]', 'must[64]'), ('other[63]', 'other[64]'),
    ])
    driver = shift(smaller((UP / 'driver.cpp').read_text()), [
        ('int other = (b[1] & 4) ? 1 : 2;', 'int other = 3;'),
        ('== 7', '== 14-LINK'),
    ])
    return h, s, f'#define LINK {n}\n' + b + driver


def local(tmp, here=HERE, classes=(0, 1)):
    up = tools()
    lib, _, body = up['sources']()
    anchor = runpy.run_path(str(lib['ANCHOR']))
    lib['catalogue']()  # validates the upstream deck file
    cases = runpy.run_path(str(HERE / 'shapes.py'))['jobs'](anchor['deck'](), classes)
    groups = up['inputs'](here)
    assert set(cases) == set(groups)

    def size(k):
        if k.startswith('0-'):
            return 7
        # Code 17 uses the two endpoints of the path, also with seven holes.
        return 17 if groups[k][1] > 3746 or k == '1-10-13-0' else 8

    def build():
        for n in sorted({size(k) for k in cases}):
            folder = tmp / str(n)
            folder.mkdir(exist_ok=True)
            h, s, driver = programs(up['E1'], body, 7 if n == 17 else n)
            if n == 17:
                driver = shift(driver, [
                    ('int other = 3;', 'int other = 2;'),
                    ('pc(b[0]) == 14-LINK', 'pc(b[1]) == 14-LINK'),
                    ('Plan a(b, cols, 0)', 'Plan a(b, cols, 1)'),
                ])
            (folder / 'fast.hpp').write_text(h)
            (folder / 'schur.hpp').write_text(s)
            (folder / 'jump.hpp').write_bytes((UP / 'jump.hpp').read_bytes())
            lib['compile_tools'](folder, folder, [join_program(lib), driver])
            (folder / 'joins').replace(tmp / 'joins')

    def cmd(k):
        return [tmp / 'joins', *cases[k], tmp / k]

    def ext(k):
        return tmp / str(size(k)) / 'extend'

    return groups, cmd, build, ext


def hard_group(tmp, key, cmd, group, endpoint):
    """Try the inner vertices only on records left open at the endpoints."""
    log = subprocess.check_output([str(x) for x in cmd], text=True)
    total, kept = map(int, re.search(r'solutions (\d+) survivor (\d+)', log).groups())
    data = (tmp / key).read_bytes()
    assert (total, kept, hashlib.sha256(data).hexdigest()) == group
    lines = data.splitlines(keepends=True)
    assert len(lines) == kept and all(len(line.split()) == 28 for line in lines)
    first = subprocess.run([endpoint], input=data, capture_output=True, check=False)
    assert first.returncode in (0, 1), first
    done, *work = map(int, first.stdout.split())
    assert done == kept and len(work) == 4
    missing = []
    for line in first.stderr.splitlines():
        label, index = line.split()
        assert label == b'OPEN' and 1 <= int(index) <= kept
        missing.append(lines[int(index)-1])
    assert bool(missing) == bool(first.returncode)
    if missing:
        more = subprocess.run([tmp / '8' / 'extend'], input=b''.join(missing),
                              capture_output=True, check=True)
        count, *extra = map(int, more.stdout.split())
        assert count == len(missing) and len(extra) == 4 and not more.stderr
        work = [x+y for x, y in zip(work, extra)]
    return key, total, kept, *work


def main(here=HERE, classes=(0, 1)):
    up = tools()
    args = up['cli']()
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        groups, cmd, build, ext = local(tmp, here, classes)
        build()

        def task(k):
            if k == '1-10-13-0':
                return hard_group(tmp, k, cmd(k), groups[k], ext(k))
            return up['run'](tmp, k, groups[k], [*cmd(k)[1:-1], None], 28, str(ext(k)))

        up['work'](args, groups, task)


if __name__ == '__main__':
    main()
