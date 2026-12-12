# Conditional column-energy bound for a 44-word binary code

Author: Zhang, Yongxian

Let 44 even binary words have length 21, minimum distance at least 10, and **exactly four unordered pairs at distance 20**. Map bits to signs (zero positive), adjoin a column of ones to obtain $W$, and write $W^\top W=44I+2P$. The column energy $K=\sum_{i<j}P_{ij}^2$ satisfies **$K\le100$**. This does not exclude four such pairs or reduce the unconditional interval $42\le A_2(21,10)\le44$.

[Four108](FOUR108.md) derives $K\equiv4\pmod8$ and excludes the eligible energies above 108. [Four100](FOUR100.md) then excludes 108. Each original ZIP carries the proof, enumeration source, hashes and reference terminals. The independent default replays reproduced the terminal files, including the regenerated charts; this run did not repeat the earlier optional full five-pair extension (18,731 input cases), which is a separate proof and is not counted as a rerun here.

## Reproduction

Use Python 3, a C++20 compiler, and GNU sha256sum. Download both ZIPs here and the following two predecessor ZIPs from the [pinned prerequisite commit](https://github.com/mxym/math/tree/551f2a5e58ebc547004385f27350a179360c4a9d/research/theory-2026-12-12/binary-a21-size44-at-most-four-long-pairs) into a single directory. Extract the two new ZIPs into separate subdirectories within it. Run `sh replay.sh ..` inside each extracted directory (first Four108, then Four100); the scripts verify the SHA-256 of their required predecessor inputs. The two independent full default outputs are [Four108](INDEPENDENT-REPLAY-108.txt) and [Four100](INDEPENDENT-REPLAY-100.txt).

| Archive | SHA-256 |
| --- | --- |
| `binary-a21-four-pair-cap108-20261212.zip` | `93b915883094d7ff6e633d5b19525016067a01f74212becd7ce35ae19e46b87f` |
| `binary-a21-four-pair-cap100-20261212.zip` | `2c3be4f5a551687809636f8f262ed401240f7d065224c6e55487b7bf6a15768d` |
| `binary-a21-size44-at-most-four-pairs-20261212.zip` | `12602e5dedb4481e53f73d559c45f3e4d05ac3f0d8e654779c361160bc5458d2` |
| `binary-a21-five-pair-sole-profile-20261212.zip` | `e4cf9c7fb12555a9f14167db7716db25fe07d40a97bb3a2b9bad237313d3694c` |
