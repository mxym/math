# Five distance-20 pairs: from Q34 to four necessary profiles

Scope throughout: exactly 44 even binary words, length 21, minimum distance at least ten, **exactly five unordered distance-20 pairs**. Delete the ten endpoints to obtain the 34 words of Z; h counts endpoints of distance-18 pairs, and q counts **ordered** distance-12 pairs in Z. Only **after all four steps** does one get q in {28,30}, i.e. 14 or 15 unordered distance-12 pairs in Z. This is a common consequence of the final four necessary profiles, not the starting five-pair bound or a count on all 44 words. None of the four profiles is asserted feasible. No unconditional exclusion of size 44 follows.

## Dependency chain

Start with the cumulative proof archive binary-a21-five-pair-q34-full-20261212.zip, SHA-256 579dce3f207c43862b5f131a1e72c3b4ec17a6d8e36d7a4df4bd16809cc95dae (Q34 README SHA-256 446551377ae32b0a3ae76f0a8a7d6a4a616077fb40e0dbcbaa3f760b61666d09). This includes the required older structure and local chart proofs. The following stages are cumulative mathematical dependencies. No stage reads files from the preceding stages at runtime.

| Stage | Uses | Effect on the original parameters | Command inside its own directory |
|:--|:--|:--|:--|
|SixEights|Q34 archive|29 necessary profiles, 6 to 12 distance-18 pairs, at least six attaining eight neighbours|sh replay.sh|
|TenPairs|SixEights|removes the 15 rows with h = 22,24, leaving 14 rows|sh replay.sh|
|NinePairs|TenPairs and SixEights|removes the five rows with h = 20, leaving nine rows|sh replay.sh|
|FourProfiles|NinePairs and preceding steps, including Q40 §1.2 and Cap68 §3.3 in the Q34 archive|removes five more rows analytically, leaving exactly the four rows in its opening table, 7 to 9 distance-18 pairs|sha256sum -c SHA256SUMS; read README.md (no new computation)|

## Fixed archive and README hashes

SHA-256 of each **complete ZIP**:
    
    b1eed58f933d262a4dfa862cacdaccb855f27bacfc4317c89dffdab260b50ea0  binary-a21-five-pair-six-eights-20261212.zip
    e5e8b40eeacc38566cecef9eb109fc72498f1c07fa2754ffa08057a84603205d  binary-a21-five-pair-ten-H-pairs-20261212.zip
    e39be9d7ee8cfc022e7516ffc17a58c41c89d5b404f57a4f599d746a10d6513e  binary-a21-five-pair-nine-H-pairs-20261212.zip
    b7f105bed48e46d5049d0db3312b3ccce17a5871cb3517b9b9c31e19f8997a69  binary-a21-five-pair-four-profiles-20261212.zip

SHA-256 of the corresponding **README.md** files in the same order:

    c4b14ca34a0ab80d15d2588faeebb3c61cb32b39bf5faac7b183a035e81b33b8  SixEights/README.md
    335d78d24a38c3e0193729f24e8ac2160065e02c47c4541fa1ea1729532f277a  TenPairs/README.md
    0ebf8cce7bd4f9a3c32fdd5084d764b083c231e4afbc731a826ac26b9b457b52  NinePairs/README.md
    48cc3e9d166a49aaf8c53dd710abc108876d6a4dd79e981e4f4b3f8a2b6b3302  FourProfiles/README.md

## Replay from four separate ZIPs

Use an empty working directory containing those ZIPs. Each has files at its own root; **do not unpack multiple ZIPs into the same directory**. Use Python 3.10+ (assertions enabled), GNU C++20, POSIX shell, unzip, sha256sum and cmp.

    set -eu
    unzip -q binary-a21-five-pair-six-eights-20261212.zip -d SixEights
    unzip -q binary-a21-five-pair-ten-H-pairs-20261212.zip -d TenPairs
    unzip -q binary-a21-five-pair-nine-H-pairs-20261212.zip -d NinePairs
    unzip -q binary-a21-five-pair-four-profiles-20261212.zip -d FourProfiles
    (cd SixEights && sh replay.sh)
    (cd TenPairs && sh replay.sh)
    (cd NinePairs && sh replay.sh)
    (cd FourProfiles && sha256sum -c SHA256SUMS)

The expensive step is SixEights: its replay checks both coverage maps and runs p2 at budget 17 on 3 then 32 representatives, p3 at budget 16 on 3 representatives, then profiles.py. Running only python3 -B profiles.py there reproduces the **parameter sieve**, not the local exclusions. The TenPairs and NinePairs replays check the archived stdout (including the optional diagnostic for NinePairs). FourProfiles uses the NinePairs cap on h with the explicitly enumerated 29-row SixEights table, followed by sign and degree arguments.

## Final two steps

Extract SoleProfile and the Final energy-three exclusion into two more fresh directories. In each run `sh replay.sh`; no stage reads files from the other directories at runtime. The last stage also offers `sh maps.sh` to verify all mappings and eligibility without repeating the extension search. Their mathematical inputs are the preceding stages. Full archive hashes for both files appear in [README.md](README.md).
