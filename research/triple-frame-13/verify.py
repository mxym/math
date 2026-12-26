"""Verify four frames, all automorphisms and the cyclic obstruction. Python 3."""

from collections import Counter
from itertools import combinations
from pathlib import Path

SYMBOLS = "0123456789ABC"
G = str.maketrans(SYMBOLS, "123056749AB8C")
TEXT = Path(__file__).with_name("proof.md").read_text(encoding="utf-8")
FULL = frozenset(range(1, 13))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def act(word):
    return "".join(sorted(word.translate(G)))


def orbit(word):
    result = set()
    for _ in range(4):
        result.add(word)
        word = act(word)
    return result


def read_array():
    grid, summary = (section.split("~~~")[0] for section in TEXT.split("~~~text\n")[1:])
    lines = grid.strip().splitlines()
    check(lines[0].split() == list(SYMBOLS), "Column labels")
    check(len(lines) == 14, "Number of rows")
    cells = {}
    for label, line in zip(SYMBOLS, lines[1:]):
        row, *entries = line.split()
        check(row == label and len(entries) == 13, f"Row label or length in {label}")
        for col, word in zip(SYMBOLS, entries):
            if word == "---":
                continue
            check(row != col, f"Occupied diagonal at {row}")
            check(len(word) == 3 and word == "".join(sorted(set(word))), word)
            check(set(word) <= set(SYMBOLS), word)
            cells[(row, col)] = word
    return cells, summary.strip().splitlines()


def check_array(cells):
    check(len(cells) == len(set(cells.values())) == 52, "Expected 52 distinct triples")
    for (i, j), word in cells.items():
        check(i in SYMBOLS and j in SYMBOLS and i != j, "Invalid cell index")
        check(len(word) == 3 and word == "".join(sorted(set(word))), word)
        check(set(word) <= set(SYMBOLS), word)
    for side in (0, 1):
        for label in SYMBOLS:
            words = [w for pos, w in cells.items() if pos[side] == label]
            expected = SYMBOLS.replace(label, "")
            check(sorted("".join(words)) == list(expected), f"Side {side}, index {label}")
    pairs = Counter(pair for block in cells.values() for pair in combinations(block, 2))
    check(pairs == {p: 2 for p in combinations(SYMBOLS, 2)}, "Pair multiplicities")
    print("13 empty diagonal cells, 52 distinct triples, 13 row and 13 column partitions.")
    print("All 78 unordered pairs occur exactly twice.")


def check_orbits(cells, summary):
    for (i, j), w in cells.items():
        check(cells[act(act(i)), act(act(j))] == act(act(w)), "Involution")
    seeds = set()
    counts = Counter()
    for line in summary:
        word, *labels = line.split()
        check(len(orbit(word)) == 4 and not seeds & orbit(word), word)
        seeds.update(orbit(word))
        expected = sorted(min(orbit(a + b)) for a, b in combinations(word, 2))
        check(labels == expected, f"Pair labels for {word}")
        counts.update(labels)
    check(seeds == set(cells.values()), "Triple orbit representatives")
    expected_counts = {min(orbit(a + b)): len(orbit(a + b)) // 2
                       for a, b in combinations(SYMBOLS, 2)}
    check(counts == expected_counts, "Pair orbit counts")
    print("Checked the involution, 13 triple orbits and 21 pair orbits.")


def partitions(remaining):
    if not remaining:
        yield ()
        return
    point = min(remaining)
    for a, b in combinations(sorted(remaining - {point}), 2):
        block = (point, a, b)
        for rest in partitions(remaining.difference(block)):
            yield (block,) + rest


def placements(blocks, used=frozenset(), seen=frozenset()):
    if not blocks:
        return int(seen == FULL)
    block = blocks[0]
    total = 0
    for c in (FULL - used).difference(block):
        translate = frozenset((x - c) % 13 for x in block)
        if translate.isdisjoint(seen):
            total += placements(blocks[1:], used | {c}, seen | translate)
    return total


def check_cyclic():
    rows = balanced = completed = 0
    for blocks in partitions(FULL):
        rows += 1
        counts = Counter(min(b - a, 13 + a - b)
                         for block in blocks for a, b in combinations(block, 2))
        if counts == {d: 2 for d in range(1, 7)}:
            balanced += 1
            completed += placements(blocks)
    check((rows, balanced, completed) == (15400, 69, 0), "Cyclic test")
    print(f"Cyclic test found {rows} partitions, {balanced} balanced, {completed} completions.")


def read_more():
    symmetry = Path(__file__).with_name("symmetry.md").read_text(encoding="utf-8")
    c4, v4, none = (s.split("~~~")[0] for s in symmetry.split("~~~text\n")[1:])

    def develop(table, transforms):
        cells = {}
        for token in table.split():
            position, word = token.split(".")
            for transform in transforms:
                move = str.maketrans(SYMBOLS, transform)
                i, j = position.translate(move)
                check((i, j) not in cells, f"Repeated position {(i, j)}")
                cells[i, j] = "".join(sorted(word.translate(move)))
        return cells

    rotations = tuple("".join(SYMBOLS[(i // 4) * 4 + (i + d) % 4]
                               for i in range(12)) + "C" for d in range(4))
    flips = tuple("".join(SYMBOLS[i ^ d] for i in range(12)) + "C" for d in range(4))
    return (
        (develop(c4, rotations), set(rotations)),
        (develop(v4, flips), set(flips)),
        (develop(none, (SYMBOLS,)), {SYMBOLS}),
    )


def automorphisms(cells):
    images = {}

    def extend():
        if len(images) == 13:
            for (i, j), word in cells.items():
                new_word = "".join(sorted(images[x] for x in word))
                if cells.get((images[i], images[j])) != new_word:
                    return
            yield "".join(images[x] for x in SYMBOLS)
            return
        i = SYMBOLS[len(images)]
        for x in SYMBOLS:
            if x in images.values():
                continue
            if any(((i, j) in cells) != ((x, y) in cells)
                   or ((j, i) in cells) != ((y, x) in cells)
                   for j, y in images.items()):
                continue
            images[i] = x
            yield from extend()
            del images[i]

    return set(extend())


if __name__ == "__main__":
    array, orbits = read_array()
    check_orbits(array, orbits)
    main_group = {SYMBOLS, SYMBOLS.translate(G).translate(G)}
    examples = ((array, main_group),) + read_more()
    for (example, expected), group_name in zip(examples, ("C2", "C4", "C2 x C2", "trivial")):
        check_array(example)
        check(automorphisms(example) == expected, f"Automorphism test for {group_name}")
        print(f"Verified full simultaneous automorphism group {group_name}.\n")
    check_cyclic()
