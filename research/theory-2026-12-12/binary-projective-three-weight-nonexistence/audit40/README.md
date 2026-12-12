# Independent check of the signed-lift stage

This supplements, but is not needed by, the three programs accompanying the [40,10] obstruction (README SHA-256 d4f0027559fba12943cbad8b8b030abbb9839ed1ea96030e43c04ed7c743c661). It reuses the original geometric enumeration in line.cpp and **replaces** the kernel/Gray lift check. It is not an independent derivation of the 276 geometric choices.

Sort the 36 points decreasingly. Use high-bit pivots on their 9-bit homogenizations (1,b) to select an affine basis of 9 points and normalize its signs to +1. Split the other 27 points into 13 and 14. Classify every subset of each block by the XOR of its points and its cardinality modulo four. Join only equal XORs with residue sum 2 modulo 4. This covers every necessary negative set without a kernel basis or Gray-code order. For every frequency the word obtained by flipping the indicated signs must have negative count 14, 18 or 22.

Use g++ -std=c++17 -O3 -march=native crossline.cpp -o crossline, then ./crossline 2>crossline.replay and compare it with crossline.log; assertions must remain enabled. The actual run ended normally: 36,246,528 normalized signs match the XOR and residue conditions, 26,819,556 pass frequency zero, and none pass all the remaining frequencies.
