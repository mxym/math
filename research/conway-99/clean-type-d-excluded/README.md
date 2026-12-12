# Exact clean type D excluded locally

Author: Zhang, Yongxian

In an SRG(99,14,1,2), the seven triangle axes at a vertex cannot have the [exact clean graph D](D.md). This exclusion does not assume a particular number of grids or an automorphism. At the 64-grid endpoint it leaves at least four vertices of types A, B or C, by the [previous endpoint argument](https://github.com/mxym/math/tree/d0a358415672bccab52b1cc1d4a2c55c4c3b4665/research/conway-99/grid-64-four-clean-types). It does not exclude any of A, B or C, lower the global bound of 64, or answer existence.

An [independent cold replay](INDEPENDENT-REPLAY.txt) regenerated all 4,128 charts on 33 sites. The relaxed exterior-cover search made 18,035,160 calls and found no cover. The [separate positive control](INDEPENDENT-CONTROL.txt) regenerated a 60-trace cover after explicitly relaxing 64 pair equations; it is not a graph realization. The original input, output, source, hashes and commands are in the archive.

Archive: `conway99-target-D-v2.tar.gz` (SHA-256 `4eac90ba4fffc151776b4341c1216795d367031fee1ffcadbcc6913c8bc28bd9`).
