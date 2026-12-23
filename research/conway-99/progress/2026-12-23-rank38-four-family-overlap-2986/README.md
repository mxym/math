# Conway 99 图的秩 38 情形必有重复的四邻点记录

作者：Zhang, Yongxian。

本次推导采用 [mxym/math 的 758d486f 版本](https://github.com/mxym/math/tree/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99) 中的计数关系。只假定强正则图的参数为 (99,14,1,2)，Seidel 矩阵模 7 的秩为 38。允许所有标记类型出现，也允许任意对称性。

## 结论

设 A 为邻接矩阵，所有标记的坐标取自 0、1、−1。016、018、026 标记 u 满足 Au = −4u，正负点各为 8、9、13 个。337 标记 b 满足 Ab = −4b − 6·1，有 2 个正点、35 个负点。前三类的两个方向都计数。337 只计上述方向。记 N016、N018、N026、B 为这四类标记在全图的数量。

每个位置由一个顶点 p 和它的四个两两不相邻的邻点 Q 组成。定义以下三种记录，均要求 p 为正点。

* 对 016、018，Q 为 p 的四个负邻点。
* 对 026，要求 p 没有正邻点，Q 为它的四个负邻点，并要求这四点两两不相邻。
* 对 337，Q 为 p 的四个零邻点，也要求它们两两不相邻。

令 m(p,Q) 为在此位置记录的不同标记数，R 为所有位置上 max(0,m(p,Q)−1) 的和。则

**R ≥ 2,986 + B。**

R 数的是每个位置保留一次后剩下的记录数。一个位置可能贡献多次，一对标记也可能在不同位置相遇。这个结论不要求有 2,986 个不同位置重复。

## 第一步，全图计数

精确有理系数给出

    8 N016 + 9 N018 + N026 + B ≥ 233703 / 4 = 58425.75.

左端为整数，因此至少为 58,426。验证程序把左端减去常数，写为 29 个已知非负量的正有理组合加上 69 个已知为零的量的有理组合。所有系数见 coefficients.json。这里 N026 为 344 U026，只计带正负单位标记的情形。其余三类直接用 G016、G018、G337。这个运算未使用任何缺席假设。

## 第二步，四类在同一批位置上计数

每个顶点的 14 个邻点组成 7 条互不相交的边，因为相邻两点恰有一个共同邻点。故位置数为 99 × C(7,4) × 16 = 55,440。

[短向量支撑引理](https://github.com/mxym/math/blob/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/short-support-packing/README.md) 给出 016、018 的正负两侧都独立，跨侧均为四度。所以每个标记分别给出 8、9 条记录。

处理 026 和 337 时需合并计算损失。使用 [026 与 337 的两个双射](https://github.com/mxym/math/blob/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/progress/2026-12-20-unit-26-37-transport.md)。

1. 对一个有向 026 标记 u，正点内部和负点内部的边数相等，记为 e，且 e ≤ 4。至少 13−2e 个正点不接其他正点。由特征方程，每个这样的正点有四个负邻点。设 a(u) 和 c(u) 分别计负点内部的边中，所在三角形的第三个顶点取正和取零的边数。每个不合格的正点至少用掉一条 a(u) 所计的边，而每条边的两端只有一个共同邻点。因此 u 至少贡献 13−2e−a(u) 条记录。
2. 337 的两正点不相邻，每个正点都恰有 10 个负邻点，余下四个为零。若其中有相邻的两个零点，该正点就给出至少一个取值为 1,0,0 的三角形。上述双射把全图这些带标记三角形一一对应到所有有向 026 中 c(u) 所计的边。因此丢弃的 337 记录至多为 Σ c(u)。这里没有假设 026 缺席。
3. 由于 a(u)+c(u) ≤ e，每个 u 留给联合计数的净贡献至少为 13−2e−a(u)−c(u) ≥ 13−3e ≥ 1。故 026 与 337 至少合计 N026 + 2B 条记录。

总记录数至少为 8 N016 + 9 N018 + N026 + 2B ≥ 58,426 + B。减去至多 55,440 个被占用位置，得证。

## 尚待解决的上界

设 C 是所有位置上的无序标记对数之和，即 Σ m(p,Q)(m(p,Q)−1)/2。必有 C ≥ R。要排除秩 38，一个充分目标是证明 R−B ≤ 2,985，也可对 C−B 证明同样的上界。后者要求更强。直接限制有几个位置发生重复并不充分。

据[短支撑计数](https://github.com/mxym/math/blob/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/short-support-packing/README.md)，同一位置若出现两个不同的 016，其差的平方范数必须为 14，这已被[范数 16 的重叠定理](https://github.com/mxym/math/blob/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/unpublished-neighbor-sieve/norm16-packing.md)排除。其余九种配对还需控制。

一个可以核查的分法如下。两条中性标记或两条 337 在同一位置相遇时，它们的差在 p 及其所有邻点上均为零。中性标记 u 和 337 标记 b 相遇时，令 d_p 为矩阵 3I−A 的第 p 列。则 h = u + b − d_p 在 p 取 −1，在所有邻点取 0，并满足 (A+4I)h = −4·1。这是因为 (A+4I)(3I−A) = −2J。下一步需要控制同一个输出能对应多少输入。尚未证明这些重复的总上界。

## 复核

解压后运行 `python3 -I verify.py`。只需 Python 标准库。验证程序核对输入摘要，以有理数在全部 138 个坐标上检查第一步，并核对第二步的数值运算。第二步的组合证明及上游假设由以上正文和链接给出。程序没有重新检验所有上游定理。

* atlas.json.gz 按[原始计数表的重建说明](https://github.com/mxym/math/tree/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/progress/2026-12-21-rank38-five-support-54)生成，只读取 native 与 ie。解压后的摘要和[公开记录](https://github.com/mxym/math/blob/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/progress/2026-12-22-terminal-six-complete-exclusion-and-verified-progress.md)中的 TRANSFER 相同。
* unres.json.gz 是[无标记缺席假设的秩 38 计数](https://github.com/mxym/math/tree/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/progress/2026-12-21-rank38-unrestricted-colored-cover)的 replay.tar.gz 内的 certificates.json.gz。形如 c.2.i.1 的名字表示从该文件下标 2 的证书中取非负行 i 的下标 1。e 表示等式。下标从零开始。
* 额外计数限制为[每条边至多两个方向](https://github.com/mxym/math/tree/758d486f18b6dc9a991c330d1f0d7b5e72b7654d/research/conway-99/progress/2026-12-21-all-rank-two-direction-cap)给出的 G121 ≤ 2772。其乘数为 21/16。


### 独立重放与完整归档
原始 ZIP SHA-256：`3e20f47582de49a034efe70b23ee6a7a8354dd4e2f70b86c7f32ed633323de7c`。将 `rank38-four-families.zip.b64.00` 至 `.12` 按序无分隔连接，base64 解码即得到原 ZIP。例如 `cat rank38-four-families.zip.b64.* | base64 -d > rank38-four-families.zip`，然后解压到独立目录运行 `python3 -I verify.py`。独立云端原包摘要匹配，29 个非负行、69 个等式及 138 坐标全部精确复验 PASS，组合推导亦核对。该结论是无条件秩38重复下界，不是完整不存在证明。
