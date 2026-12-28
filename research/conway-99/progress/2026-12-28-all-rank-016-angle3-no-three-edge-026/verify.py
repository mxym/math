"""Regenerate every source and check every completion at one marked root."""
import argparse
import base64
import concurrent.futures
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PROGRESS = HERE.parent
JOINS = PROGRESS / '2026-12-25-all-rank-016-angle3-no-edgeless-026/joins.cpp'
SINGLE = PROGRESS / '2026-12-28-rank38-pure-red-two-edge-complete/single-inverse.cpp'

# Orbits used in the double-root anchor census. In each joining there is
# exactly one orbit 14, up to exchanging the two source vectors.
TRIPLES = {0: (0, 1, 8), 1: (0, 1, 10), 6: (0, 2, 8),
           14: (0, 3, 13), 18: (0, 5, 10), 20: (0, 5, 13)}
COUNTS = {
    (0, 14): ((34290, 6076), (35514, 6442)),
    (1, 14): ((11470, 1346), (13117, 1693)),
    (6, 14): ((19146, 3059), (20215, 4283)),
    (14, 18): ((24009, 3681), (22831, 3983)),
    (14, 20): ((18305, 3175), (16976, 2792)),
}


def read(path, digest):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest
    return data.decode()


def adapt(text, edits):
    for old, new, count in edits:
        assert text.count(old) == count, old
        text = text.replace(old, new)
    return text


def generate():
    # Both sources use triples (0, q, c). The old first source hardcoded q=3.
    joins = read(JOINS, 'a5898eb9b3cf44f40fca4f02c144aa00f82b9f497e8009c3f1fd5aede0d847e5')
    joins = adapt(joins, [
        ('int a=0,b0=3;', 'int a=0,b0=c0R;', 1),
        ('bit(0)|bit(3)', 'bit(0)|bit(c0R)', 1),
        ('if(argc<9)return 1;', 'if(argc!=10)return 1;c0R=atoi(argv[9]);', 1),
    ])
    source = read(SINGLE, '65d1988422ef5d23d800099dd967ab8bfdfbafde400fd7cf7977060f8138973e')
    source = source[:source.index('int main(')]
    # The two support masks meet on {0,1,2}. All occurrences of 30 in
    # this pinned body are initial-board sizes, strides or bit offsets.
    source = adapt(source, [
        ('CP=9,FP=255,FM=255<<8,GP=9|(63<<16),GM=255<<22',
         'CP=7,FP=507,FM=4|(127<<9),GP=3|(63<<16),GM=4|(127<<22)', 1),
        ('30', '29', 25), ('array<U,6>', 'array<U,7>', 2),
        ('i<6;i++', 'i<7;i++', 3), ('v<64;v++', 'v<128;v++', 1),
        ('size()==6)', 'size()==7)', 1), ('d>6-', 'd>7-', 1),
        ('if((f&9)!=9)', '', 1), ('((f^g)&9)', '((f^g)&7)', 1),
    ])
    return joins, source + (HERE / 'driver.cpp').read_text()


def compile_tools(tmp):
    for stem, text in zip(('joins', 'extend'), generate()):
        path = tmp / (stem + '.cpp')
        path.write_text(text)
        subprocess.run([os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                        str(path), '-o', str(tmp / stem)], check=True)


def run(tmp, key, bits):
    _, i, j, rev = map(int, key.split('-'))
    a, q, c = TRIPLES[i]
    assert a == 0
    path = tmp / key
    command = [tmp / 'joins', rev, *TRIPLES[j], 0, path, c, 3, q]
    log = subprocess.check_output(list(map(str, command)), text=True)
    found = re.search(r'solutions (\d+) survivor (\d+)', log)
    total, n = map(int, found.groups())
    assert (total, n) == COUNTS[i, j][rev]
    assert 0 < n < 50000
    rows = path.read_bytes().splitlines(keepends=True)
    assert len(rows) == n and all(len(row.split()) == 29 for row in rows)
    data = base64.b64decode(bits, validate=True)
    assert len(data) == (n + 7) // 8
    roots = int.from_bytes(data, 'little')
    assert roots < 1 << n
    boards = b''.join((b'1 ' if roots >> k & 1 else b'0 ') + row
                      for k, row in enumerate(rows))
    report = subprocess.check_output([str(tmp / 'extend')], input=boards)
    done, sleeves, extensions = map(int, report.split())
    assert done == n
    return key, total, n, sleeves, extensions


def main():
    if not __debug__:
        raise RuntimeError('run with Python assertions enabled')
    cli = argparse.ArgumentParser()
    cli.add_argument('-j', type=int, default=1)
    args = cli.parse_args()
    expected = sorted([f'3-{i}-{j}-{r}' for i, j in COUNTS for r in range(2)])
    hints = [row.split() for row in (HERE / 'roots.txt').read_text().splitlines()]
    assert [k for k, h in hints] == expected
    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        compile_tools(tmp)
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.j) as pool:
            futures = [pool.submit(run, tmp, k, h) for k, h in hints]
            results = []
            for future in futures:
                row = future.result()
                print(*row, flush=True)
                results.append(row)
        digest = hashlib.sha256()
        for k in expected:
            digest.update((tmp / k).read_bytes())
        assert digest.hexdigest() == '77bf4f3cc24bb0bea1ef957c031949599cbf9e4fbb64ccdf74a43a62713c2bcf'
        sums = [sum(row[i] for row in results) for i in range(1, 5)]
        assert sums[:2] == [215873, 36530]
        print('VERIFIED', *sums)


if __name__ == '__main__':
    main()
