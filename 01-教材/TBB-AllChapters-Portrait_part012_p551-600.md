# p535 <span style="color:#c0392b;">Elementary Real Analysis（初等实分析）</span>

> <span style="color:#7f8c8d;">行内双语翻译 · Part012（书页 535–584）</span>
> <span style="color:#7f8c8d;">范围：第 13 章 Metric Spaces（度量空间）§13.1–§13.9（含等距同构、可分空间、完备空间、压缩映射与 Banach 不动点定理）</span>
> <span style="color:#7f8c8d;">源文件：TBB-AllChapters-Portrait_part012_p551-600.pdf（书页 = 全书 PDF 页 − 16，= 本 part 内页序 + 534）</span>
> <span style="color:#7f8c8d;">Second Edition (2008) · Brian S. Thomson, Judith B. Bruckner, Andrew M. Bruckner</span>
> <span style="color:#7f8c8d;">**格式：** 中文主体 + `English term（中文翻译）` 嵌入 · 深红标题 · 蓝色标签 · fenced math block · 无英文原句</span>
> <span style="color:#7f8c8d;">**习题区**（各节 Exercises、Notes 提示区 p.535–536 等）按约定跳过不收录</span>

---



<!-- page 551: 书页 535, §— Notes（第 12 章章末注释） -->
> <span style="color:#7f8c8d;"> p 535 ｜ §— Notes（第 12 章章末注释）</span>

<!-- page 552: 书页 536, §— Notes（第 12 章章末注释） -->
> <span style="color:#7f8c8d;"> p 536 ｜ §— Notes（第 12 章章末注释）</span>


<!-- page 553: 书页 537, §13.1 Introduction（引言） -->
> <span style="color:#7f8c8d;"> p 537 ｜ §13.1 Introduction（引言）</span>

> <span style="color:#7f8c8d">书页 537 — 第 13 章章题 + §13.1 引言（开始）</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 教材开篇提醒你 $C[0,1]$ 不是域，这不是废话，而是一次范式警告。原因很具体：$C[0,1]$ 中凡是能取到零点的连续函数 $f$，其"倒数" $1/f$ 在该点无定义，不可能连续，所以"非零元素的除法"在此失效，域的公理（除零元外都有乘法逆元）被打破。这与你 📖 离散数学 6.042J 里区分的"域 vs 环 vs 代数"一脉相承——同一底集可以加载不同的公理集，得到不同的代数结构。真正的关键是本节**逆向出发点**：第 1–12 章你是在 $\mathbb{R}$ 上先用距离推出了 open set（开集）、极限、紧致、 uniform convergence（一致收敛）等一串概念；现在要反过来，把"距离满足什么公理"作为唯一地基，让整座分析大厦从抽象的 $d$ 重新长出。这是构建主义最典型的"解构—重组"：先证明每一块砖彼此独立，你才能认出哪面墙可以拆掉换结构。类比 CSAPP 里先拆到 cache 层次才明白哪些优化可移植，这里先拆到公理层次，才知道哪些分析结论只依赖距离、能整体搬到别的空间。

---

## p537 第 13 章 度量空间 METRIC SPACES

## p537 §13.1 引言（Introduction）

实数系统 $\mathbb{R}$ 并不仅仅是对象的集合。它还具有各种我们在前面诸章中得以利用的结构。其中有允许我们对数进行加、减、乘、除运算的 algebraic structure（代数结构）。还有由 $<$（或 $\leq$、$>$、$\geq$）给出的 $\mathbb{R}$ 上的 order structure（序结构）。此外还有由 $|x-y|$ 给出的 $\mathbb{R}$ 中两两元素之间的 distance（距离）概念。这些结构以各种方式相互作用。

事实上，我们正是借助这些结构来刻画实数系统 $\mathbb{R}$ 的：粗略地说，我们可以称 $\mathbb{R}$ 是唯一的 complete ordered field（完备有序域）（习题 1.11.3）。这些结构相互作用的一些简单方式可见于本节末尾的 exercises（习题）中。

现在，除了 $\mathbb{R}$ 之外，还有许多在 analysis（分析学）中重要的对象集合。我们在较早的章节中已经遇到过其中若干（例如序列的集合或函数的集合）。其中许多具有自然的代数结构（不必然是它们构成域），自然的序结构（不必然满足 1.3 节中所列的公理），以及一个或多个自然的距离概念。

例如，考虑区间 $[0,1]$ 上连续函数构成的集合 $C[0,1]$。在通常的函数加法与乘法定义之下，$C[0,1]$ 并非 field（域）。它的确满足另一种代数结构——algebra（代数）——的公理（见习题 13.1.2）。若当对每个 $x\in(0,1)$ 都有 $f(x)\leq g(x)$ 时记为 $f\leq g$，那么 $\leq$ 便提供了一种序结构，但这一结构并不满足 1.4 节为 $\mathbb{R}$ 所指明的公理。不过它的确满足另一组公理，即 partially ordered set（偏序集）的公理。（习题 13.1.2 与 13.1.3 使这最后两条陈述精确化。）

在连续函数的两两之间，也存在若干可加以考虑的"距离"概念。我们将在本章看到其中一部分。我们将基于距离概念，在对象集合上发展一种抽象结构。由此得到的结构称为 metric space（度量空间）。这种抽象结构可施加于任何非 empty set（空集）合上。

以抽象的方式来发展这些内容最为高效，但我们将花费大量时间把理论应用于 concrete（具体的） metric space（度量空间）。我们的具体例子将相当多样。特别是，我们的应用将包括这样的 metric space（度量空间）——其元素由若干截然不同的对象组成，例如 sequence（序列）、函数与集合。

你也许希望回顾 $\mathbb{R}$（以及 $\mathbb{R}^n$）中两点之间距离概念在前面诸章中是如何起作用的。由距离概念，我们得到了初等分析学的其他核心概念，即 open set（开集）、序列极限、邻域、

> <span style="color:#7f8c8d">（书页 537 正文至此结束，因分页在 "邻域" 处断开，以下续于 538 页。）</span>

---

<!-- page 554: 书页 538, §13.1 Introduction（引言） -->
> <span style="color:#7f8c8d;"> p 538 ｜ §13.1 Introduction（引言）</span>

> <span style="color:#7f8c8d">书页 538 — 承上续句 + §13.1 习题区</span>

<span style="color:#2471a3;font-weight:bold;">[note]</span> 续上页：……极限、连续函数等。

$\mathbb{R}$ 中初等实分析学的整个学科从根本上依赖于距离这一概念。

> <span style="color:#7f8c8d">*（本页其余部分为 §13.1 习题区（Exercises 13.1.1–13.1.7，含 Notes 288–289），按约定跳过，不翻译、不收录。）*</span>



<!-- page 555: 书页 539, §13.2 Metric Spaces—Specific Examples（度量空间——具体例子） -->
> <span style="color:#7f8c8d;"> p 539 ｜ §13.2 Metric Spaces—Specific Examples（度量空间——具体例子）</span>

> <span style="color:#7f8c8d">书页 539 · §13.2 度量空间——具体例子（Metric Spaces—Specific Examples）</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.2 看着像在"复述" $\mathbb{R}$ 上的 $|x-y|$，实则完成一处抽象化的关键铺垫：它把 $\mathbb{R}$ 的度量身份确立为"通常度量"，并允许你在任意子集 $A\subset\mathbb{R}$（$\mathbb{Q}$、$\mathbb{N}$、Cantor 集、$\{1/k\}$）上沿用同一函数作为度量——这正是定义 13.6 subspace（子空间）与例 13.3 discrete metric（离散度量）之前的脚手架。"在 $A$ 上继承同一函数"之所以值得认真对待，因为它是" subspace（子空间）"（定义 13.12）的雏形，还埋下隐患：同一底集可配多个度量，不同度量可能改写"哪个序列收敛"。Cantor 集被点名也非随意，你将在 §13.5 之后再次用到它——它是"不可数、紧致、却无 isolated points（孤立点）的奇异标本"，与 Bolzano–Weierstrass 及 §13.6 的 compactness（紧致性）论述直接挂钩。此刻只需抓住：度量不是既定的天赐，而是你先选定、再当作约定固定下来的结构。

---

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这三步奠基值得按顺序记：莫里斯·弗雷歇（Maurice Fréchet，1878–1973）1906 年在博士论文《Sur quelques points du calcul fonctionnel》（论泛函演算的几个要点）中首次给出一类抽象"距离空间"，初衷正是把**函数当作点**来研究——这是 20 世纪泛函分析的胚胎；1914 年费利克斯·豪斯多夫出版《集合论基础》（Grundzüge der Mengenlehre），才正式定名"metrische Räume"（metric space（度量空间）），并把距离推广成抽象的"邻域系统"，从而开创拓扑学分支（其生年勘误见上文 §13.1 的页内说明）；1920 年代 Stefan Banach 再在度量上加 norm（范数）与 completeness（完备性），得到 Banach space（巴拿赫空间）。这条师承链对脚手架的意义是：<strong>"把函数当点"</strong>不是修辞技巧，而是整条现代分析学的主线。

---


在 §1.10 中，我们通过绝对值的概念引入了实直线 $\mathbb{R}$ 的度量结构。对 $x, y \in \mathbb{R}$，我们把
```math
d(x, y) = |x - y|
```
称作 $x$ 与 $y$ 之间的距离。我们认定了距离函数（distance function）$d$ 所具有的四条性质：

1. $d(x, y) \geq 0$　[一切距离都是正的或零。]
2. $d(x, y) = 0$ 当且仅当 $x = y$　[不同的点彼此间隔一个正距离。]
3. $d(x, y) = d(y, x)$　[距离是对称的，即从 $x$ 到 $y$ 的距离与从 $y$ 到 $x$ 的距离相同。]
4. $d(x, y) \leq d(x, z) + d(z, y)$　[triangle inequality（三角不等式）；直接从 $x$ 走到 $y$ 不会比先走到 $z$ 再到 $y$ 更远。]

我们所做的与极限概念及收敛有关的所有工作，归根结底都建立在 $d$ 的这四条性质之上。研读过第 11、12 章中 euclidean spaces（欧几里得空间）$\mathbb{R}^n$ 的读者已经看到，点 $x$ 与 $y$ 之间的欧几里得距离
```math
d(x, y) = \|x - y\|,
```
同样满足这些性质。

牢记这些事实，我们将把 metric space（度量空间）的定义建立在一种具有这些性质的度量之上。下列概念归功于莫里斯·勒内·弗雷歇（Maurice René Fréchet，1878–1973），他在 1906 年的博士论文中予以引入。" metric space（度量空间）"（metric space）这个名称并非一开始就使用，而是后来在 1914 年由费利克斯·豪斯多夫（Felix Hausdorff，1868–1942）提出；他承接了弗雷歇的思想，在其上发展并加以推广，从而创立了如今被称为 topology（拓扑学）的数学分支。度量空间（metric space）在拓扑学的研究中起着根本性的作用。<span style="color:#7f8c8d">*（原书此处将 Hausdorff 生年误写为 1869，实为 1868 年 11 月 8 日生；译文已按史实勘误。）*</span>

<span style="color:#2471a3;font-weight:bold;">[definition]</span> **定义 13.1：** 设 $X$ 是任一非 empty set（空集）。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 度量定义的四条公理并非互相独立——揪出冗余正是第一性原理的乐趣。由公理 (2)(3)(4) 可反推出公理 (1)：取中间点 $z=x$，则 $0=d(x,x)\le d(x,y)+d(y,x)=2d(x,y)$，立得 $d(x,y)\ge 0$，非负性是"免费的"。所以距离的全部几何内容都压在公理 (2)(3) 尤其 triangle inequality（三角不等式） (4) 上。公理 (2)"零距离当且仅当同一点"保证了极限的唯一性，可视为 6.042J 中 equivalence relation（等价关系）的"同一性"层面被距离重新编码。三角不等式（triangle inequality）则是分析学一切"逐站逼近"策略的总发动机——它允许你经由中间点分步逼近目标，TBB 第 11 章 compactness（紧致性）里那些"先分区间、再并区间"的论证骨架都靠它。与 Strang 中 norm（范数）公理 $\|x+y\|\le\|x\|+\|y\|$（也叫 triangle inequality（三角不等式））对照，可见 norm（范数）正是"度量公理"与"线性结构"在向量空间上的交汇点。

---
> <span style="color:#7f8c8d;">TBB §13.2, p.539</span>

若函数
```math
d : X \times X \to \mathbb{R}
```
满足以下四条条件，则称之为 metric（度量）：

1. 对一切 $x, y \in X$，有 $d(x, y) \geq 0$。
2. $d(x, y) = 0$ 当且仅当 $x = y$。
3. 对一切 $x, y \in X$，有 $d(x, y) = d(y, x)$。

<!-- page 556: 书页 540, §13.2 Metric Spaces—Specific Examples（度量空间——具体例子） -->
> <span style="color:#7f8c8d;"> p 540 ｜ §13.2 Metric Spaces—Specific Examples（度量空间——具体例子）</span>

> <span style="color:#7f8c8d">书页 540 · §13.2 续（定义 13.1 完，例 13.2–13.4）</span>

4. 对一切 $x, y, z \in X$，有 $d(x, y) \leq d(x, z) + d(z, y)$。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.4/13.5 把平面几何的距离推广到任意 $n$，其 triangle inequality（三角不等式）严格化全押在柯西–施瓦茨（Cauchy–Schwarz）不等式上。这条不等式的极简形式 $|\sum a_kb_k|\le\sqrt{\sum a_k^2}\,\sqrt{\sum b_k^2}$ 你已在 Strang 的线性代数里以"内积的 Cauchy–Schwarz"见过（也见习题 3.5.13、8.3.10、§11.2）。它的直觉是一句话：**两个向量的夹角余弦值最大为 1**。真正值得内化的操作是"向量化"：把坐标差 $x-y$ 看成向量 $(x_1-y_1,\dots,x_n-y_n)$，距离 $\|x-y\|$ 就是它的长度，于是 triangle inequality（三角不等式）等价于"边长之和不小于第三边"——这正是 Strang 里 $\|u+v\|\le\|u\|+\|v\|$。这类"把收敛/距离问题翻译成向量与 norm（范数）问题"的套路，第 11 章你已在 $n$ 维紧凑化中用过。附一个 CSAPP 的警钟：计算机里真的算 $\sqrt{\sum (x_k-y_k)^2}$ 时会有浮点舍入（尤其当各 $x_k$ 很大时平方后可能上溢），所以"数学上成立"与"机器上算得准"是两回事——这是精确度量与浮点近似的第一道裂缝。

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.2：** 我们已知在实数集 $\mathbb{R}$ 上，函数
> <span style="color:#7f8c8d;">TBB §13.2, p.540</span>
```math
d(x, y) = |x - y|
```
是一个度量，因为它正是我们据以建立定义的模型。这一度量时常被称为 usual metric（通常度量），因为在多数（但非全部）实数研究中，采用的都是这个度量。

为汇集一些有趣例子，我们可以考虑任一子集 $A \subset \mathbb{R}$。度量是相同的；说得更精确些，我们取在 $A$ 上的度量是定义在 $A \times A$ 上的函数 $d_A$，满足 $d_A(x, y) = |x - y|$。通常这种精密度并无必要，我们只需称之为"通常度量"。下列各例在后续部分都被证明是有用的：

1. $A = \mathbb{Q}$，有理数集
2. $A = \mathbb{N}$，自然数集
3. $A = K$，Cantor 集
4. $A = \{1/k : k = 1, 2, 3, \ldots\}$

□

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.3：（离散空间，Discrete Space）** 设 $X$ 是任一非 empty set（空集）。对 $X$ 中的点 $x$ 与 $y$，令

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> discrete metric（离散度量）看似无聊，实则揭示了最重要的先验事实：**度量是"我们赋予"集合的，而非集合自带**。对任意非 empty set（空集）合定义 $d(x,y)=1\ (x\ne y)$，四条公理全部成立，这说明任何集合（不管多"大"）都能成为 metric space（度量空间）。既然度量可以这么随意地指定，那么"哪列序列收敛"就完全由你选的度量决定——这解释了教材为什么反复强调必须交代当时用的是哪一个度量（定义 13.6 前后的提醒、习题 13.2.6 在 $\mathbb{R}^2$ 上另给两个度量皆此意）。离散度量（discrete metric）下收敛极其严苛：只有"几乎恒等于某点"（从某项起不再变动）的序列才收敛，因为任何别的序列只要有一项与 limit point（极限点）不同，距离就恒为 1、绝不趋于 0。这个极端例子像 CSAPP 里"最坏情况"的标尺：有了它，你才能掂量通常度量"允许一点点靠近都算收敛"是多么宽松、多么依赖 0 的累积。日后做聚类/近邻这类数据任务，距离一旦退化成离散，任何"接近"概念都会瓦解——这便是度量意义之所在。

---
> <span style="color:#7f8c8d;">TBB §13.2, p.540</span>
```math
d(x, y) = 1 \quad \text{若 } x \neq y \ (\text{且 } d(x, x) = 0)
```
则 $d$ 是 $X$ 上的一个度量。（请自行验证。）这个空间看起来可能没什么意思，但把它记在心里是有用的，因为它有助于避免某些错误观念。（参见例 13.18。）

□

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.4：（欧几里得平面，the Euclidean Plane）** 设
> <span style="color:#7f8c8d;">TBB §13.2, p.540</span>
```math
\mathbb{R}^2 = \mathbb{R} \times \mathbb{R} = \{(x_1, x_2) : x_1, x_2 \in \mathbb{R}\}
```
对 $x = (x_1, x_2)$ 与 $y = (y_1, y_2)$，定义
```math
d_2(x, y) = \sqrt{(x_1 - y_1)^2 + (x_2 - y_2)^2}
```
你会认出，这正是初等几何中计算平面内距离的通常做法，并且可以容易地验证 $d_2$ 确实是 $\mathbb{R}^2$ 上的一个度量。

条件 (4) 不过是熟悉的 triangle inequality（三角不等式）。它的直观内涵是："两点之间最短距离"是沿着连接这两点的直线。其严格证明依赖于柯西-Cauchy-Schwarz inequality（柯西-施瓦茨不等式），你或许已从习题中熟悉它（例如习题 3.5.13、3.5.14 与 8.3.10）。这一内容在第 11 章中也已涉及。

□



<!-- page 557: 书页 541, §13.2 Metric Spaces—Specific Examples（度量空间——具体例子） -->
> <span style="color:#7f8c8d;"> p 541 ｜ §13.2 Metric Spaces—Specific Examples（度量空间——具体例子）</span>

> <span style="color:#7f8c8d">书页 541 …</span>

## p541 <span style="color:#c0392b;">§13.2 度量空间——若干具体例子（Metric Spaces—Specific Examples）</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.2, p.541</span>
**例 13.5（欧几里得 $n$ 维空间 Euclidean $n$-dimensional space）**：设
```math
\mathbb{R}^n = \mathbb{R} \times \mathbb{R} \times \cdots \times \mathbb{R}
= \{(x_1, x_2, \ldots, x_n) : x_i \in \mathbb{R},\ i = 1, 2, \ldots, n\}.
```
对 $x = (x_1, x_2, \ldots, x_n)$ 与 $y = (y_1, y_2, \ldots, y_n)$，定义
```math
d_2(x, y) = \sqrt{(x_1 - y_1)^2 + (x_2 - y_2)^2 + \cdots + (x_n - y_n)^2}.
```
一如既往，$d_2$ 是 $\mathbb{R}^n$ 上的一个 metric（度量）。其中的 triangle inequality（三角不等式）（第 (4) 式）可由 Cauchy–Schwarz 不等式（柯西–施瓦茨不等式）直接推出（参见 §11.2）。$\square$

> <span style="color:#7f8c8d">*（译者注：下面一段紧接举例，引出度量空间的正式语言。）*</span>

当 $d$ 是集合 $X$ 上的一个度量时，我们把 $X$ 称为"配备"了度量 $d$ 的 metric space（度量空间）。精确的说法体现在下面的定义之中，不过你大概会发现讲课时老师谈论 metric space（度量空间）的方式并没有这么正式。

> <span style="color:#7f8c8d">*（页眉：度量空间 Metric Spaces）*</span>

<span style="color:#2471a3;font-weight:bold;">[definition]</span>
> <span style="color:#7f8c8d;">TBB §13.2, p.541</span>
**定义 13.6**：一个 metric space（度量空间）是一个有序对 $(X, d)$，其中 $X$ 是非 empty set（空集）合，而 $d$ 是 $X$ 上的一个度量。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 定义 13.6 的精髓在一个记号：度量空间（metric space）是**有序对** $(X,d)$，而不是底集 $X$。这等于宣告：**集合 $X$ 本身不是 metric space（度量空间），$X$ 配上度量的组合才是**。于是同一底集 $X$ 上若放两个不同的度量 $d$ 与 $e$，就得到两个不同的 metric space（度量空间）、可能刻画出完全不同的"哪个序列收敛"与"哪些集合开"。这与 6.042J 中你学的代数结构如出一辙——群也是 (carrier, 运算) 的对子，环、域同理，都是"结构挂在底集上"。这也呼应 CSAPP 中"同一个 bit 串，解释成 int 还是 float 取决于类型标签"：同一像素、同一函数集，解释成什么"距离"由你选定的度量标签决定。教材随即约定，上下文明确时可用 $X$ 简称整个空间，但你要清楚这是**记号省略**，不是把 $d$ 丢掉了。例 13.14 会再次用它敲打你：$C[a,b]$ 换一个积分度量就不再是 $M[a,b]$ 的 subspace（子空间）——底集相同、度量不同，空间即不同。

---

有时候，$X$ 上的这个度量可以由上下文得知。在这种情况下，我们常把记号加以简化，用"$X$"而不是"$(X, d)$"来称呼这个 metric space（度量空间）。特别是，当不会产生混淆时，我们约定 $\mathbb{R}$ 配备的是通常的 euclidean metric（欧几里得度量）
```math
d(x, y) = |x - y|.
```
同一个集合 $X$ 上可以存在许多不同的度量。如果在讨论中同时涉及不止一个度量，我们就必须交代清楚，在讨论的某个特定位置考虑的究竟是哪一个度量。（参见习题 13.2.6，那里在空间 $\mathbb{R}^2$ 上给出了另外两个有趣的度量；习题 13.6.31 则说明，当两个度量同时使用而处理又不够严谨时，会引出怎样的错误。）

我们将在下一节讨论另外几个 metric space（度量空间）。

> <span style="color:#7f8c8d">\*（本页其余部分为 §13.2 节习题区，按约定跳过。）\*</span>

<!-- page 558: 书页 542, §13.2 Metric Spaces—Specific Examples（度量空间——具体例子）, Problems -->
> <span style="color:#7f8c8d;"> p 542 ｜ §13.2 Metric Spaces—Specific Examples（度量空间——具体例子）, Problems</span>

> <span style="color:#7f8c8d">书页 542 …</span>

> <span style="color:#7f8c8d">\*（本页全部为 §13.2 节习题区 13.2.3–13.2.10，按约定跳过。）\*</span>



<!-- page 559: 书页 543, §13.3 Additional Examples（补充例题） -->
> <span style="color:#7f8c8d;"> p 543 ｜ §13.3 Additional Examples（补充例题）</span>

> <span style="color:#7f8c8d">书页 543 …</span>

> <span style="color:#7f8c8d">\*（本页最上方为 §13.2 节习题区的收尾：内容为要求验证"配备 norm（范数）的向量空间可通过定义 $d(x, y) = \|x - y\|$ 视为度量空间"的练习，其中利用了 $\|x\| \ge 0,\ \|x\| = 0$ 当且仅当 $x$ 是 $X$ 的零元、$\|\alpha x\| = |\alpha|\,\|x\|$、$\|x + y\| \le \|x\| + \|y\|$ 等性质，按约定跳过。）\*</span>

## p543 <span style="color:#c0392b;">§13.3 补充例题（Additional Examples）</span>

我们此前已经提到，metric space（度量空间）的元素可以是种种不同集合里的对象。本节我们介绍几个重要的 metric space（度量空间），它们的元素是序列或函数。习题 13.3.9 给出一个重要 metric space（度量空间）的例子，其元素是集合——即 $[0, 1]$ 的闭的非空子集。

### p543 <span style="color:#c0392b;">13.3.1 序列空间（Sequence Spaces）</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.543</span>
**例 13.7（Hilbert 空间 Hilbert space——$\ell_2$）**：当我们把 $n$ 元组（$n$-tuple）

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这里藏着一个可复用的证明策略模板，我命名为<strong>"有限化—取极限"</strong>。第一步先证隐患点：$\ell_2$ 的元素是无穷序列，$d_2(x,y)$ 是一到无穷的级数，得先证明它**有限**才谈得上是个数——用的是比较判别法，靠 $(x_k\pm y_k)^2\le2(x_k^2+y_k^2)$ 把未知级数压在两个已知收敛的级数下面（这正是第 9 章级数工具）。第二步处理 triangle inequality（三角不等式）：直接在无穷级数上证明很别扭，于是退回到对每个**有限前缀** $n$ 证明 $\sqrt{\sum_{k=1}^n(x_k-y_k)^2}\le\cdots$（有限和只是例 13.5 的 $\mathbb{R}^n$ 情形，Cauchy–Schwarz 直接收尾），最后令 $n\to\infty$ 取极限。这里"逐项取极限保住 $\le$"需要小心验证——恰恰因为不等式是"每个前缀都成立"，极限才继承了它。这套"先有限、过渡极限"的手法在你以前读 TBB uniform convergence（一致收敛）、积分换序时反复出现，值得当作肌肉记忆存档；它和 CLRS 中"先解较小的输入再外推"的归约哲学同构。

---

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.7 可以看成把例 13.5 的 Euclidean norm（欧氏范数）从有限个坐标一路推向无穷多个坐标：$\ell_2$ 由平方可和序列组成，即 $\sum x_k^2<\infty$，距离取 $d_2(x,y)=\sqrt{\sum(x_k-y_k)^2}$。你熟悉的"有限长向量"在这里被换成"无穷长向量"，但几何直觉没有变：$d_2$ 仍是勾股定理式的求和开方，只是求和从 $n$ 项变成了收敛级数。注意 $\sum x_k^2<\infty$ 这条限制不是摆设：度量必须是实值函数，若平方和发散，$d_2$ 会变成 $+\infty$，空间就不成其为 metric space（度量空间）。这正好是 Strang 的 linear algebra（线性代数，MIT 18.06）里 $\|x\|=\sqrt{\sum x_i^2}$ 的无限维版本，那一章的内积、正交、 norm（范数）脚手架可以原样搬过来。顺带说，$\ell_2$ 上还有内积 $\langle x,y\rangle=\sum x_k y_k$，Cauchy–Schwarz（柯西–施瓦茨）不等式保证该级数绝对收敛，$\|x\|_2^2=\langle x,x\rangle$ 正好恢复 norm（范数）——这是 Strang 内积一节可以无缝衔接的下一块跳板。以 David Hilbert（1862–1943）命名并非偶然：正是 Hilbert 系统研究这类平方可和序列空间，使它成为 20 世纪泛函分析与量子力学的发源地之一。量子力学里一个态正是 $\ell_2$（或其复版本）中的单位向量；内积结构是否完备、 norm（范数）定义是否得当，直接决定理论能否自洽——这套脚手架你在 Strang 内积一节已经搭过，只是坐标从有限变成了可数无穷。值得立刻做的思想实验是代入例末的数：$x=\{3,4,0,\dots\}$、$y=\{0\}$ 时 $d_1=3+4=7$，$d_2=\sqrt{3^2+4^2}=5$，$d_\infty=\max\{3,4\}=4$。同一对点在不同度量下距离不同，这不是无伤大雅的记号差异：它预告了 §13.5 之后"同一个收敛命题，换一个度量就可能失效"的主题——一个序列可以在这个度量下逼近目标、在另一个度量下远离目标。

---
```math
x = (x_1, x_2, \ldots, x_n)
```
替换为序列
```math
x = \{x_1, x_2, \ldots\}
```
时，欧几里得 $n$ 维空间 $\mathbb{R}^n$ 的推广便自然出现。令 $\ell_2$ 表示所有满足
```math
\sum_{k=1}^{\infty} (x_k)^2 < \infty
```
的实数序列构成的集合。对 $x = \{x_1, x_2, \ldots\}$ 与 $y = \{y_1, y_2, \ldots\}$，定义
```math
d_2(x, y) = \sqrt{\sum_{k=1}^{\infty} (x_k - y_k)^2}.
```
由此得到的 metric space（度量空间） $\ell_2$ 通常称为 sequential（序列）Hilbert 空间，以当时最重要且最具影响力的数学家之一 David Hilbert（1862–1943）命名。我们来验证 $d_2$ 是 $\ell_2$ 上的一个 metric（度量）。显然对 $x, y \in \ell_2$，$d_2(x, y) \ge 0$，但我们还必须检验 $d_2(x, y)$ 是有限的。由初等不等式
```math
(x_k \pm y_k)^2 \le 2(x_k^2 + y_k^2)
```
我们看到，级数 $\sum_{k=1}^{\infty} x_k^2$ 与 $\sum_{k=1}^{\infty} y_k^2$ 的收敛可推出级数 $\sum_{k=1}^{\infty} (x_k - y_k)^2$ 的收敛。因此对所有 $x, y \in \ell_2$，均有 $d_2(x, y) < \infty$。显然，$d_2(x, y) = 0$ 当且仅当 $x = y$。对称性（symmetry）条件（第 (3) 式）也是显然的。

我们再来验证 triangle inequality（三角不等式）。在此空间中，它取如下形式
```math
\sqrt{\sum_{k=1}^{\infty} (x_k - y_k)^2} \le \sqrt{\sum_{k=1}^{\infty} (x_k - z_k)^2} + \sqrt{\sum_{k=1}^{\infty} (z_k - y_k)^2}.
```
> <span style="color:#7f8c8d">（上式即原文标号 (1)。）</span>

<!-- page 560: 书页 544, §13.3 Additional Examples（补充例题） -->
> <span style="color:#7f8c8d;"> p 544 ｜ §13.3 Additional Examples（补充例题）</span>

> <span style="color:#7f8c8d">书页 544 …</span>

由 Cauchy–Schwarz（柯西–施瓦茨）不等式可以推出，对所有 $n \in \mathbb{N}$，
```math
\sqrt{\sum_{k=1}^{n} (x_k - y_k)^2} \le \sqrt{\sum_{k=1}^{n} (x_k - z_k)^2} + \sqrt{\sum_{k=1}^{n} (z_k - y_k)^2}.
```
> <span style="color:#7f8c8d">（上式即原文标号 (2)。）</span>

我们把从 Cauchy–Schwarz 不等式推出 (2) 的过程留作习题。在 (2) 中令 $n \to \infty$，我们便得到 (1)，从而验证了 $d_2$ 的 triangle inequality（三角不等式）。$\square$

<span style="color:#2471a3;font-weight:bold;">[note]</span>
**注（Note）**：我们提到，例 13.7 被称为实 $\ell_2$ space（real $\ell_2$）。我们常常研究的复（complex）版本，应用于满足 $\sum_{k=1}^{\infty} |z_k|^2 < \infty$ 的复数序列 $\{z_1, z_2, \ldots\}$，两者所差之处只在于，这里我们必须对一对复数序列 $z = \{z_1, z_2, \ldots\}$ 与 $w = \{w_1, w_2, \ldots\}$ 定义
```math
d_2(z, w) = \sqrt{\sum_{k=1}^{\infty} |z_k - w_k|^2}.
```
它仍是一个度量，其证明与此前类似，只是现在要使用 complex modulus（复模）的性质。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.544</span>
**例 13.8**：令 $\ell_1$ 为所有满足 $\sum_{k=1}^{\infty} |x_k| < \infty$ 的实数序列 $\{x_k\}$ 构成的集合，并令

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> $\ell_1,\ell_2,\ell_\infty$ 是同一个 $p$- norm（范数）家族 $\ell_p=\{\{x_k\}:\sum|x_k|^p<\infty\}$ 在 $p=1,2,\infty$ 的三个特例，只是教材把 $p=\infty$ 单独取出用 $\sup$ 定义，而不把它说成 $p\to\infty$ 的极限。你在 Strang 的 linear algebra（线性代数，MIT 18.06）里认识过 $\|x\|_p=(\sum|x_i|^p)^{1/p}$，这里正是它在无限维的翻版。包含链 $\ell_1\subset\ell_2\subset\ell_\infty$ 不是显然的，而是可证的结论：若 $\sum|x_k|<+\infty$，则足够靠后的项满足 $|x_k|<1$，此时 $x_k^2\le|x_k|$，比较判别法给出 $\sum x_k^2<+\infty$；平方可和又显然推出 $|x_k|$ 有界（其实还推出 $x_k\to0$）。它对应一个直觉：**绝对可和比平方可和更苛刻**，越往左对序列尾部的衰减速度要求越高。例末的距离不等式 $d_1\ge d_2\ge d_\infty$ 也非偶然：一般地 $1\le p\le q\le\infty$ 时 $\|x\|_p\ge\|x\|_q$，故 $\ell_p\subset\ell_q$，且越小的 $p$ 给出越大的距离。这里要小心方向感：$d_\infty$ 只看最坏的一个坐标，数值最小、最宽松；$d_1$ 把每个坐标差都加起来，数值最大、最苛刻。所以 $d_1$-收敛蕴含 $d_\infty$-收敛，正如算法分析里 worst-case 上界蕴含 average-case 上界（CLRS《算法导论》）——都是"更强的判据蕴含更弱的判据"。含金量在习题 13.3.6：它让你判断这三个集合的包含关系在什么意义下给出 subspace（子空间）——提示是：子空间（subspace）要求以同一个度量看待，底集的包含不等于 subspace（子空间）的包含。

---
```math
d_1(x, y) = \sum_{k=1}^{\infty} |x_k - y_k|.
```
我们容易验证 $d_1$ 是 $\ell_1$ 上的一个度量。度量空间（metric space） $(\ell_1, d_1)$ 可粗略地描述为所有 absolutely convergent series（绝对收敛级数）构成的空间。$\square$

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.544</span>
**例 13.9**：令 $\ell_\infty$ 表示实数全体有界序列构成的集合，令 $x = \{x_1, x_2, \ldots\}$ 与 $y = \{y_1, y_2, \ldots\}$，并令
```math
d_\infty(x, y) = \sup_k |x_k - y_k|.
```
同样地，容易验证 $(\ell_\infty, d_\infty)$ 是一个 metric space（度量空间）。（我们把这个验证留作习题 13.3.3。）这个空间 $\ell_\infty$（有时记作 $m$）可粗略地描述为所有有界序列构成的空间。$\square$

这三个空间 $\ell_1$、$\ell_2$ 与 $\ell_\infty$ 在诸多方面彼此相关。例如，你应当能够利用对 series convergence（级数收敛）的学习来证明
```math
\ell_1 \subset \ell_2 \subset \ell_\infty.
```
于是，在最小的空间 $\ell_1$ 上，我们可以定义三个度量；它们各不相同，也都很重要。例如，若
```math
x = \{3, 4, 0, 0, \ldots\} \quad \text{与} \quad y = \{0, 0, \ldots\},
```
则 $d_1(x, y) = 7$、$d_2(x, y) = 5$ 而 $d_\infty(x, y) = 4$。注意此例中成立的不等式
```math
d_1(x, y) \ge d_2(x, y) \ge d_\infty(x, y).
```
你是否认为，只要 $x$ 与 $y$ 是任意绝对 convergent sequence（收敛序列），这些不等式就一般地成立？



<!-- page 561: 书页 545, §13.3 Additional Examples（补充例题） -->
> <span style="color:#7f8c8d;"> p 545 ｜ §13.3 Additional Examples（补充例题）</span>

> <span style="color:#7f8c8d">书页 545 …</span>

> <span style="color:#7f8c8d">*（本节为 §13.3 Additional Examples（补充例题）的续页。）*</span>

<span style="color:#2471a3;font-weight:bold;">[figure]</span>

![图 13.1](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAsUAAAHHCAIAAADYibLZAAAACXBIWXMAAC4jAAAuIwF4pT92AAA8U0lEQVR4nO3dB3iNZ//A8RIRatXo33qVipVaNUN5EbOoraJaFDXeKkXUSOlllqKKmiVa4zViV1vUSFCCIGoUCVKCEEmEDNn933/3+3/e1KreZ9xnfD+Xq5fmRPLLOU/O+Z5znud+XvgDAADANC/oHgAAANg9egIAAJiKngAAAKaiJwAAgKnoCQAAYCp6AgAAmIqeAAAApqInAACAqegJAABgKnoCAACYip4AAACmoicAAICp6AkAAGAqegIAAJiKngAAAKaiJwAAgKnoCQAAYCp6AgAAmIqeAAAApqInAACAqegJAABgKnoCAACYip4AAACmoicAAICp6AkAAGAqegIAAJiKngAAAKaiJwAAgKnoCQAAYCp6AgAAmIqeAAAApqInAACAqegJAABgKnoCAACYip4AAACmoicAAICp6AkAAGAqekLR1atXXV1d58yZo3sQAAD0oycU/fvf/37hhRfeeecd3YMAAKAfPaGIngAAwEBPKKInAAAw0BOK6AkAAAz0hCJ6AgAAAz2hiJ4AAMBATyiiJwAAMNATiugJAAAM9IQiegIAAAM9oYieAADAQE8ooicAADDQE4roCQAADPSEInoCAAADPaGIngAAwEBPKKInAAAw0BOK6AkAAAz0hCJ6AgAAAz2hiJ4AAMBATyiiJwAAMNATiugJAAAM9IQiegIAAAM9oYieAADAQE8ooicAADDQE4roCQAADPSEInoCAAADPaGIngAAwEBPKKInAAAw0BOK6AkAAAz0hCJ6AgAAAz2hiJ4AAMBATyiiJwAAMNATiugJAAAM9IQiegIAAAM9oYieAADAQE8ooicAADDQE4roCQAADPSEInoCAAADPaGIngAAwEBPKKInAAAw0BOK6AkAAAz0hCJ6AgAAAz2hiJ4AAMBATyiiJwAAMNATiugJAAAM9IQiegIAAAM9oYieAADAQE8ooicAADDQE4roCQAADPSEInoCAAADPaGIngAAwEBPKKInAAAw0BOK6AkAAAz0hCJ6AgAAAz2hiJ4AAMBATyiiJwAAMNATiugJAAAM9IQiegIAAAM9oYieAADAQE8ooicAADDQE4rsridWr17dpk2boUOHLl26NCgo6P79+7onAgA4DnpCkd31hLe39wt/Vrp06bZt244ePVqkRkhISEpKiu4ZAQD2ip5QZHc9kZycvHnz5smTJ7/99tseHh45cuR4JC9cXFwqVqzYtWvXiRMnbty4MTQ0NCMjQ/fUAAD7QE8osrueeERKSsqvv/4qforRo0e/9dZbZcqUeeEx+fPnb9q0qa+v77Zt2yIjI3WPDACwXfSEInvvicfdv3//yJEjS5cuHTp0qMiIQoUKPZIXpUqVevvtt2fNmnXw4MHExETd8wIAbAg9ocjxeuJxYWFh4sccMmSIp6dnzpw5H3lzpHr16gMHDly+fPnZs2d5ZwQAnBw9ocgZeiKr1NTUo0ePfv311++++2758uUfeekiX758Xl5eY8aM+fHHH+Pj43UPCwCwNnpCkbP1xCNiY2N37NgxceLENm3aFClS5JGXLurXr+/r67t3796kpCTdkwIArIGeUOTkPfGIS5curVmzZuDAgRUqVMjaFm5ubo0bN540adIvv/ySmpqqe0wAgKXQE4roiae5cePGypUr33///dKlS2dtizx58rRq1eqLL74IDg5OT0/XPSYAwJzoCUX0xPO4fPnysmXLxLVUrFixrG1RoECB9u3bi4uioqJ0zwgAMAN6QhE98XedO3duwYIFnTt3znokarZs2Tw9PSdPnnzy5MnMzEzdMwIAFNETiugJZRkZGSEhIbNmzfLy8sq6TGfx4sX79eu3ZcsWjhABALtDTyiiJ8wiLi5u/fr17733XuHChY2wcHV1bdGixZw5c8LCwnQPCAB4LvSEInrCvNLT0w8dOjRmzJgqVapk3dOifPnyw4YN27t3L6crAwBbRk8ooicsJzw8fP78+a1atXJzczPColChQoMHDz548CBrcQKADaInFNETVpCQkLBly5Z+/foVLVrUCIuSJUsOHTr08OHD7L8JALaDnlBET1iTSIcDBw4MHjw4a1i88sorI0aMOHr0qO7pAAD0hCp6Qov09PSAgIBBgwZlXeS7TJkyo0aNOnHihO7pAMB50ROK6Am9RFjs3r37gw8+yLqaRbly5Xx9fU+dOqV7OgBwOvSEInrCRqSmpu7YsaNPnz4vvfSSERYVK1YcP378+fPndU8HAM6CnlBET9ialJSU7du39+zZM3/+/EZY1KtXb8mSJXFxcbqnAwAHR08ooidsVnJy8tatWzt06GAsvpkrV64ePXrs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7Ns34bPPZkyfvnfPHnN9TVgUPaGInnAkS5cuzZ07t7hBCxYs6O/vb81vTU84rQsXLsiV1l577bXIyEjd46i4cuVKvXr1ZI6PGDGCZSudHD2hiJ5wMKGhocY9o7e3d0xMjHW+788//yy+Y6NGjazz7WBTwsPDy5QpIzaA8uXL2+Z68M+wdu1auQfS//zP/+zcuVP3ONCPnlBETzie9PT06dOn58yZUy5QsWPHDut80+HDh1vne8EGXb9+vUKFCmKTK1269CU7ORgyPj7eeJewVatWt27d0j0RbAI9oYiecFRnzpx5/fXX5X1l//792aUcliYej6tUqSK2t+LFi//222+6x/kLx48fL1++vJhWlLctrOAC20FPKKInHFhqaur48eNdXFzETVy2bNmDBw/qnggOLjo6umbNmmJ7e/nllzUevfxsaWlpM2fOlKt8iqQ4ceKE7olgW+gJRfSEwwsODvbw8JBnERs1ahT7msGi4uLi3njjDbG9vfTSS0eOHNE9zqNE5cjiEfr16+dIK2fAXOgJRfSEM3jw4MHHH38sj4WrXLnyyZMndU8ERyYepJs0aSI2trx58+7fv1/3OP+RlJQkelq+XOfu7h4QEKB7ItgoekIRPeE8AgMD5U74rq6uU6dOTUtL0z0RHJZ48H7zzTfFxpY7d+5du3bpHuePffv2iYaQJ+Pw8fFxyDXCYS70hCJ6wqncv3+/f//+8sXeunXrhoaG6p4IDislJaVjx46yX7du3aprjNjY2L59+8ptvmrVqsHBwbomgb2gJxTRE05ox44dclFh8dxx3rx57NkOC0lLS+vevbvY0nLkyLF27VrrD7Bx40a5fGfOnDknT56cmppq/Rlgd+gJRfSEcxJP2t599135pM3T05MnbbCQ9PT0Pn36iM0se/bs3377rdW+7/Xr1zt06CC38Pr169v+8auwHfSEInrCmW3atKlgwYLy0I/+/fvfuXNH90RwQJmZmR9++KHczMxykq2//HaLFi3Knz+/PK3XvHnzMjIyLP1N4UjoCUX0hJMTDdGvXz956EehQoXEHbHyne/69evZIQNPJB7jP/74Yyu8SnHhwoWGDRvKlyVatmwZHh5uue8FR0VPKKInIBw9erRWrVryXvj1118PCgr6u18hODhY/Nu2bdtaYjw4AEsnRWpq6uTJk93c3OT58L777juzfws4CXpCET0BKSMjY8mSJYULF5ZV8f7779++ffv5/znnF8VfypoUK1asMONX3rx5szx7iNC1a1fOxAFT0BOK6AlkdefOnQEDBsi3PwoUKDBv3rznXKaCnsDzMHtSnDx5snHjxrIkSpQosWXLFtO/JpwcPaGInsDjgoOD69atK++jq1Wr9jxLHNITeE5Zk2LVqlXKX+fmzZt9+vSR7ZsnT54pU6awShXMgp5QRE/giTIyMpYuXWq8/dGjRw9x9/2Mz6cn8PyyJsXq1av/7j8X3SDqQTSEPGZEVMWzN07gb6EnFNETeIbY2NhBgwbJp4B58+adNWvW097+oCfwt2RNCnEv9Pz/as2aNaVKlZKZ27hxY05GA7OjJxTRE/hL4i7b09NT3oN7eHjs3bv38c+hJ/B3ZU0KUQl/+flBQUHGduju7r5582YrDAknRE8ooifwPMRdv5+fX5EiReS9ebNmzY4ePZr1E+gJKMiaFM9YkPvq1aty3W6hcOHCX331VUpKijXnhFOhJxTRE3h+d+/eHTt2rHzfWmjXrt2vv/4qL6InoCZrUqxfv/6RS+Pj4319fXPlyiXPKzZixAixEWqZE86DnlBET+DvioqKEg8A8i4+W7Zs3bp1u3DhAj0BZU9MioyMDD8/v2LFisl47dixY1hYmN454SToCUX0BNREREQMGDBAPGUU24+Li0uzZs3oCSjLmhTr1q3z9/evVq2asWBrQECA7gHhROgJRfQETHH58uWePXvKA0AE8WySI/egRiTFkCFDXshCbE5+fn6czQtWRk8ooidgut9++61Vq1byMSBXrlw+Pj6cqhR/S3Jy8qJFi0qXLm3EhLhTSkhI0D0XnBE9oYiegLls2rSpRYsW8sEgb96848ePj4uL0z0UbJ2Ihi+//LJEiRJyyylevHijRo3EX3LkyLFx40bd08EZ0ROK6AmY16FDh7y8vORjQ8GCBUVV3LhxQ/dQsEUiN6dMmWIchFymTJnFixcnJycb+1K4urr+8MMPuseE06EnFNETsIQ9e/YYSw+JJ5rdu3dXOAc6HFVUVJSvr2/+/PnlFlKpUqWVK1dmXXpVJMXgwYPFRW5ubmJb0jgqnBA9oYiegOXs3LmzdevWxt6aderUEdsbKxE5s+vXrw8fPvzFF180jt3YsGHDE/e4FEnRp08f8Tm5c+c+ePCg9UeF06InFNETsLTQ0NCPPvoob968xk77kyZNun37tu65YFXHjx8fOHBgzpw55WZQv379H3/8UUTDM/5Jenq6t7e3+OT8+fMfO3bMaqPCydETiugJWMe9e/fmzJnj7u4uH07E40rv3r1PnDihey5Y1v3795csWVKzZk3jwI1mzZrt27fvOf95Wlpahw4d5L44p0+ftuiogERPKKInYE0ZGRnbt2+Xi19JDRs23LBhw9NOWwr7FRwc/MEHHxirs7u5ub377rsKu9GkpKTIo5GLFCly/vx5S4wKZEVPKKInoMXZs2cHDBiQO3du+WBTqlSp6dOnR0dH654Lprp3796iRYtef/11Ixk9PDy++uqrmJgY5a+ZmJjYuHFj8aVKlix56dIlM04LPI6eUERPQKPY2NgvvvjilVdekQ88Ii/69+//yJlLYS/EDde3b1/jBYlcuXK999575tqVMj4+Xh4xVLp06YiICLN8TeCJ6AlF9AS0S09P37hxo1zFSHJ3d//000/PnTunezT8tbi4uAULFlSvXt24+V577bW5c+eKWDT7N6pRo4b4+uXKlYuMjDTvFwcM9IQiegK248SJE3369ClQoIDxyFStWrXp06f//vvvukfDExw4cEDcXsbBn7ly5erVq9ehQ4cs9x2joqIqV64svleVKlXE3y33jeDM6AlF9ARsTXJy8pYtW7p16yZPiS41aNBAPAnmIUS7jIwMUQwjR440VsiWj+5ff/313bt3rTBAZGSkPEqoRo0aLOgOS6AnFNETsFnx8fGrVq1q06ZNjhw55OOWi4tLq1atVqxYce/ePd3TOZeUlJSdO3cOGDCgaNGiRkaIm6Nt27aHDx+28jARERHyzGH16tUTG4mVvzscHj2hiJ6A7YuOjl6yZEnjxo2NpTZz5crVuXPnTZs2JScn657OkYlHa39//+7duxtrY7/w8JRdAwcO3LVrl8alTsPCwkqWLCmGadKkSWJioq4x4JDoCUX0BOzI9evXv/zyy9q1axuPbXny5BFPkefOnfvbb7/pns5x3LlzZ9myZeKKdXNzM67q8uXLjxo1Kigo6InLY1vf+fPn5bnEWrVqxSLuMCN6QhE9AXsUGho6ceJE8Qj3QhYlSpTo3bv36tWrb926pXtAuxQeHv7VV181atQoe/bsxrVaq1atqVOn2uaxNr/++mvBggXFkB07dmRJNJgLPaGInoBdO3PmzOzZs1u3bm0cZSBVrVp1xIgRO3fu5MXwZ0hPTz916tT8+fO7d+8u90gwdoxo2rTp119/fe3aNd0z/oWjR4/K92LEjyB+HN3jwBHQE4roCTiGlJSUwMBAX1/fOnXqZH16nTNnTi8vr88//zw4ONhGXqjXKyEhISAgYOLEia1atcqXL1/WCMudO7d4or9ixQpT1rK0voMHD8qFVgcNGqR7FjgCekIRPQHHExsbu3HjxoEDB5YtWzbr42XBggVbtmz56aefbt269caNG7rHtJ7IyMhNmzZ9/PHHdevWdXFxyXqdFClSpF27djNnzjx06JD97oUgblAZkSIodc8Cu0dPKKIn4NiuXLmyZMmSLl26yDfasypevHj79u0nT578008/hYeH657UnBITE4ODg8UP3qtXL+Ocrln3rOzdu7efn58j7cQqfhz5082dO1f3LLBv9IQiegJOIiMj4/z58ytXrhwyZEi9evWyLpYl5c2bt06dOn369Jk1a9bOnTuvXr2qe+TndefOndOnT69bt048O+/QoUPZsmWNA2ulHDly1K1bd/jw4Zs3b3bgnVVnzJghf97Vq1frngV2jJ5QRE/AOaWlpYWEhCxdurR///7169fPusi3IV++fNWrV+/YseOIESPmz5+/ffv2s2fP3r9/X9fMqamp4eHhe/bs+eabb0aNGtWlS5caNWpkXRnCIHrC3d29U6dOU6ZMCQgISEpK0jWzlY0ePVr207Zt23TPAntFTyiiJwDp+vXru3btmj17dr9+/Tw9PZ/4OC0VKlSoUqVKDRs27NChwwcffDBmzJiZM2f6+flt2bIlMDDw9OnTly9fvnbtWuxDf3mASWZmZkxMTFhY2PHjxw8cOCBm8Pf3X758+fTp04cPH/7ee+81b968cuXKL7/88tPmeeHhCd9btmw5cuTIb7/9Vnwd5wmIR4grc8CAAS883LdUXJm6x4FdoicU0RPA00RGRoo++Oabb3x8fDp37ly/fv1//OMfxuLfWhQrVqxu3brdunUbNWrU4sWLRXxcvHiRRUKzSk9P79q1q7iuRBGKttM9DuwPPaGIngD+FvEM+ObNmyEhIT/++OO33347derUESNGvP/+++3bt2/YsGHlypWLFy/+0ksvPbIexrO99NCrr776+uuvN27cWHypnj17Dh06dMKECXPnzl21apV4qn3lyhX7Pf7CysQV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)
**图 13.1**：$C[a,b]$ 中函数 $f$ 与 $g$ 之间的距离。图示在区间内取到最大值的一个点 $z$。

### p545 <span style="color:#c0392b;">13.3.2 函数空间（Function Spaces）</span>

当我们所指的 metric space（度量空间）的元素是函数时，我们常用"function space（函数空间）"这一术语。函数空间在二十世纪 analysis（分析学）的发展中扮演了重要角色。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.545</span>
**例 13.10**：我们用 $C[a, b]$ 表示 $[a,b]$ 上连续函数构成的集合。为了界定两个连续函数 $f$ 与 $g$ 之间的"距离"，我们度量它们图像曲线上各点之间的最大 vertical（竖直）距离。于是我们采用如下的 metric（度量）：

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.10 第一次真正把"函数"当作"点"落实成度量：$C[a,b]$ 中两个函数 $f,g$ 的距离取它们图像的最大竖直间隔 $d(f,g)=\max_{a\le t\le b}|f(t)-g(t)|$。这里用 $\max$ 而非 $\sup$ 是合法且要紧的：因为 $f,g$ 连续，$|f-g|$ 也连续，而闭区间上的连续函数必取最大值——这正是前几章连续函数部分的 Extreme Value Theorem（极值定理）在新场景里被再次征用（其本质是 $[a,b]$ 的 compactness（紧致性），本章稍后会给出一般形式）。这个距离的几何直觉是"最严格的一位裁判"：只要在某一个点 $t$ 上两个函数差得很远，整个距离就被拉大，哪怕在其余位置几乎重合。不妨代入 $f(t)=t$、$g(t)=t^2$（$t\in[0,1]$）：$d(f,g)=\max_{t\in[0,1]}(t-t^2)=1/4$，最大值在 $t=1/2$ 取到；与例 13.14 的积分距离 $1/6$ 对比，同一对函数被两种度量打了不同的分。它与第 9 章的 uniform convergence（一致收敛）有直通关系：$d(f_k,g)<\varepsilon$ 的意思正是对**所有** $t\in[a,b]$ 同时有 $|f_k(t)-g(t)|<\varepsilon$，即 uniform convergence（一致收敛）定义里的那个公共 $\varepsilon$；所以 $d(f_k,g)\to0$ 意味着**在全区间同步逼近**，不再允许个别点拖后腿。这个 $\max$ 定义满足度量三公理也不难验证：三角不等式（triangle inequality）来自对每个 $t$ 有 $|f(t)-h(t)|\le|f(t)-g(t)|+|g(t)-h(t)|$，先对右边取 $\max$ 再对左边取 $\max$ 即可。对照例 13.14 的积分度量你会看到鲜明对比：那里是平均差异说了算，这里是最大差异说了算。两个度量并存于同一底集 $C[a,b]$，正是理解定义 13.6 为什么强调"度量是空间的一部分"的最好注脚：同一个集合配上不同度量，就变成不同的 metric space（度量空间），收敛与逼近的含义也随之改变。

---
```math
d(f, g) = \max_{a \le t \le b} |f(t) - g(t)|.
```
图 13.1 展示了区间内取得该最大值的一个点 $z$。（我们知道最大值必然存在，因为 $|f - g|$ 是连续的。）易于验证，$d$ 是 $C[a,b]$ 上的一个度量。$\square$

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.545</span>
**例 13.11**：通过转而考察 $[a,b]$ 上全体有界函数的集合，可以把 $[a,b]$ 上连续函数的空间扩大。我们用 $M[a,b]$ 表示定义在 $[a,b]$ 上的有界函数集合。对于 $f, g \in M[a,b]$，我们以大致相同的方式定义一个度量，即度量 $f$ 与 $g$ 图像曲线之间的最大竖直距离，但这一次我们不能确信最大值一定取得到。因此我们写成

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.11 的改动只有一字之差：把 $\max$ 换成 $\sup$，而动机是第一位的——底集变了。把底集从连续函数 $C[a,b]$ 扩成有界函数 $M[a,b]$ 后，$|f-g|$ 不再保证连续，闭区间上的最大值未必取得到。形式地写，$M[a,b]$ 上的 sup 度量是 $d_\infty(f,g)=\sup_{a\le t\le b}|f(t)-g(t)|$；三条公理照旧成立， triangle inequality（三角不等式）的证法与连续情形一字不差：对每个 $t$，$|f(t)-h(t)|\le|f(t)-g(t)|+|g(t)-h(t)|\le d_\infty(f,g)+d_\infty(g,h)$，左边取 $\sup$ 即得。一个直观例子：在 $[0,1]$ 上取 $g=0$，$f(t)=t$（$0\le t<1$）、$f(1)=0$，则 $|f-g|$ 的上确界是 1，却没有一个点真的取到 1：$t$ 越接近 1 差越接近 1，却永远差一点。但你仍可以用 $\sup$ 描述上确界距离：$f,g$ 有界保证 $|f-g|$ 有上界，实数的 completeness（完备性）保证有界非 empty set（空集）合的上确界作为实数存在，它不必真的被某个点顶到。所以规则很简单：**能保证取到用 $\max$，不能保证就用 $\sup$，两者恰在连续情形不谋而合**（教材特意点出：$f,g$ 连续时两个度量一致）。这正是你在第 9 章 uniform convergence（一致收敛）定义里早已遇到的上界—上确界之辨，现在被抬升为度量定义里的语法问题。进一步看，$C[a,b]$ 是 $M[a,b]$ 中由连续函数组成的子集；在 sup 度量下，$M[a,b]$ 中的收敛 $d_\infty(f_k,g)\to0$ 恰好就是 uniform convergence（一致收敛）——每个点处的差都被同一个 $\varepsilon$ 控制。这既是第 9 章的复习，也是本章稍后 uniform convergence（一致收敛）正式登场前的第一块跳板。

---
```math
d(f, g) = \sup_{a \le t \le b} |f(t) - g(t)|.
```
> <span style="color:#7f8c8d">（上式即原文标号 (3)。）</span>
这常被称为上确界度量（supremum metric，sup metric）。易于验证 $(M[a,b], d)$ 是一个 metric space（度量空间）。尤其要注意的是，如果 $f$ 与 $g$ 是连续函数，那么这个度量所赋的距离 $d(f, g)$，与前一例中 $C[a,b]$ 空间里那个度量所赋的距离相同。$\square$

这两个例子引入了 metric space（度量空间）的"subspace（子空间）"这一重要概念。有界函数空间 $M[a,b]$ 在自身内部含有连续函数空间 $C[a,b]$，并且两者的度量是相一致的。

<span style="color:#2471a3;font-weight:bold;">[note]</span>
**注（Note）**：既然我们的主题是 metric space（度量空间），我们打算把 subspace（子空间）理解为相对于该结构（即度量）而言的。你也可能曾在线性代数课程里见过的 vector space（向量空间）的背景下学过" subspace（子空间）"；那完全是另一种含义，你应当避免混淆这两种含义。

## p545 <span style="color:#c0392b;">子空间（Subspaces）</span>

<!-- page 562: 书页 546, §13.3 Additional Examples（补充例题） -->
> <span style="color:#7f8c8d;"> p 546 ｜ §13.3 Additional Examples（补充例题）</span>

> <span style="color:#7f8c8d">书页 546 …</span>

<span style="color:#2471a3;font-weight:bold;">[definition]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.546</span>
**定义 13.12**：若 $(X, d)$ 是一个 metric space（度量空间）且 $A \subset X$，则称 $(A, d)$ 为 $(X, d)$ 的一个 subspace（子空间）。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 定义 13.12 语义很薄：$A\subset X$ 配上同一个度量 $d$ 就是 metric space（度量空间）意义下的 metric subspace（子空间）$(A,d)$。形式上说， subspace（子空间）里的度量就是 $d$ 限制在 $A\times A$ 上的函数 $d|_A$；因为三条公理对 $X$ 中一切点都成立，限制到 $A$ 上自然一条不少。但教材特意加注提醒你别跟 Strang 的 linear algebra（线性代数，MIT 18.06）里的 subspace（子空间）混淆，这是两套完全不同的结构。线性 subspace（子空间）要求**对加法与数乘封闭**：像过原点的平面，向量随便拉伸、叠加都还留在里面；度量 subspace（子空间）**只要求继承同一个度量**，除 $A$ 是 $X$ 的子集外别无他求，所以 $\mathbb R$ 的任意非空子集（连 $\mathbb Q$、Cantor 集都行）自动成为 metric space（度量空间）。线性 subspace（子空间）的反例随手可得：$\mathbb R^2$ 中不过原点的直线，向量一相加就滑出去，因此不是线性 subspace（子空间）；但它作为 $\mathbb R^2$ 的度量 subspace（子空间）没有任何问题。第二个反差在收敛上：$X$ 中收敛的序列在 subspace（子空间） $A$ 中**不一定**收敛——教材在 subspace（子空间）一节的注给出范本：$1/n\to0$ 在 $\mathbb R$ 和 subspace（子空间） $[0,1]$ 中都成立，但在 subspace（子空间） $(0,1)$ 中不成立，因为 limit point（极限点） $0\notin(0,1)$。收敛在 subspace（子空间）里可继承的判据也很干净：若 $a_k\to a$ 在 $X$ 中成立且 $a\in A$，则在 $(A,d)$ 中也成立，因为判定式 $d(a_k,a)\to0$ 根本没变；反之若 $a\notin A$，$(A,d)$ 里根本没有名为 $a$ 的点，收敛无从谈起。可以类比 MIT 6.042J《计算机科学中的数学》里"子集继承性质"与"对运算重新封闭"的区分：度量 subspace（子空间）更接近"截取"——把距离函数限制到子集上即可；线性 subspace（子空间）更接近"封闭"——少了封闭性就塌缩，连 subspace（子空间）都不是。

---

注意，度量在 $A$ 上和在 $X$ 上必须是同一个。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.546</span>
**例 13.13**：例如，取 $X = \mathbb{R}$ 及通常的度量
```math
d(x, y) = |x - y|,
```
则 $\mathbb{R}$ 的任何非空子集 $A$ 都成为 $(X, d)$ 的一个 subspace（子空间），只要我们在该 subspace（子空间）上对 $x, y \in A$ 使用同一个度量 $d(x, y) = |x - y|$。$\square$

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.3, p.546</span>
**例 13.14**：令 $X$ 表示 $[a,b]$ 上的连续函数。定义

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.14 用一个小计算同时给你三个洞察。其一，底集仍是 $[a,b]$ 上的连续函数，但距离改用积分 $e(f,g)=\int_a^b|f(t)-g(t)|\,dt$，量的是两图像之间的**平均**夹面积，而非例 13.10 的**最坏**竖直距离——$f(t)=t$ 与 $g(t)=t^2$ 在 $[0,1]$ 上，$e=\int_0^1(t-t^2)\,dt=1/6$，而 $d=\max_{t\in[0,1]}(t-t^2)=1/4$（在 $t=1/2$ 取到），同一对函数在两个度量下被打了不同的分。其二，它把定义 13.12 的规则钉死：底集 $C[a,b]$ 固然包含在 $M[a,b]$ 里，但配了积分度量的 $(C[a,b],e)$ 不是配了 sup 度量的 $(M[a,b],d)$ 的 subspace（子空间），因为 subspace（子空间）必须继承**同一个**度量；反过来，$(C[a,b],d)$ 才是 $(M[a,b],d)$ 的 subspace（子空间）。其三，这是平均 vs 最坏母题的又一实例，与 CLRS《算法导论》里 average-case vs worst-case 同构：积分度量像平均情况，把差异摊到整个区间；sup 度量像最坏情况，只盯最差的一个点。积分度量下，函数可以在越来越窄的区间里保持大值而不让总积分变大；sup 度量则专抓这种大值。它埋下的伏笔是习题 13.4.13：同一个 $C[0,1]$，在 sup 度量下收敛的序列是否在积分度量下也收敛？答案是单方向成立——$d\le\varepsilon$ 时 $e\le\varepsilon(b-a)$，所以 sup 收敛蕴含积分收敛；反之不然，例如 $f_k(t)=t^k$ 满足 $e(f_k,0)=1/(k+1)\to0$ 但 $d(f_k,0)=1\not\to0$。这让你提前嗅到"不同度量诱导不同收敛类"的 metric equivalence（度量等价）思想。

---
```math
e(f, g) = \int_{a}^{b} |f(t) - g(t)|\, dt.
```
我们再次容易验证 $(X, e)$ 是一个 metric space（度量空间）。注意，若在 $[0,1]$ 上取 $f(t) = t$ 而 $g(t) = t^2$，则
```math
e(f, g) = \int_{0}^{1} |t - t^2|\, dt = \frac{1}{6}.
```
例 13.10 中的度量则相当不同，因为它会给出
```math
d(f, g) = \max_{0 \le t \le 1} |t - t^2| = 1/4.
```
因此，尽管 $X$ 被包含在集合 $M[a,b]$ 的内部，它却不能被视为空间 $M[a,b]$ 的 subspace（子空间），因为它被赋予了不同的度量。$\square$

> <span style="color:#7f8c8d">*（本页其余部分为 §13.3 节习题区，含习题 13.3.1–13.3.4，按约定跳过。）*</span>



<!-- page 563: 书页 547, §13.3 Additional Examples（补充例题）, Problems -->
> <span style="color:#7f8c8d;"> p 547 ｜ §13.3 Additional Examples（补充例题）, Problems</span>

> <span style="color:#7f8c8d">书页 547 …</span>

> <span style="color:#7f8c8d">\*（本页为 §13.3 节「Additional Examples（补充例题）」习题区，按约定跳过。）\*</span>

> <span style="color:#7f8c8d">\*（页内含习题 13.3.5–13.3.10：其中 13.3.5 讨论定义在 $[0,1]$ 上全体可积函数构成的空间 $R[0,1]$ 及其上的度量候选 $d(f,g)=\int_0^1 |f(t)-g(t)|\,dt$；13.3.6 要求验证序列空间包含关系 $\ell_1 \subset \ell_2 \subset \ell_\infty$ 并判断彼此是否互为子空间；13.3.7 研究有界实值函数空间 $M(\mathbb{R})$ 以及 supremum metric（上确界度量）$d(f,g)=\sup\{|f(t)-g(t)|:t\in\mathbb{R}\}$，并考察常数函数、多项式、连续函数等是否为其子空间；13.3.8 讨论集合间距离 $\mathrm{dist}(A,B)=\inf\{|a-b|:a\in A,\ b\in B\}$ 并指出其并非度量；13.3.9 为 Hausdorff metric（Hausdorff 度量）的逐步构造练习；13.3.10 则以 $(0,1)$ 上连续函数相异点所成开区间的总长度定义度量。以上均为习题，按约定不翻译。）\*</span>

<!-- page 564: 书页 548, §13.4 Convergence（收敛） -->
> <span style="color:#7f8c8d;"> p 548 ｜ §13.4 Convergence（收敛）</span>

> <span style="color:#7f8c8d">书页 548 …</span>

## p548 <span style="color:#c0392b;">§13.4 收敛（Convergence）</span>

我们回忆一下，sequence（序列）$\{x_k\}$ converges to（收敛到）$x_0$，当且仅当 $|x_k - x_0|$ 收敛到零，也就是说，当且仅当
```math
d(x_k, x_0) \to 0,
```
其中 $d$ 是通常的 metric（度量）。这种收敛的含义可以推广到 metric space（任意 metric space（度量空间））上。

<span style="color:#2471a3;font-weight:bold;">[definition]</span>
> <span style="color:#7f8c8d;">TBB §13.4, p.548</span>
**定义 13.15**：设 $(X, d)$ 是一个 metric space（度量空间）。设 $\{x_k\}$ 是 $X$ 中成员构成的一个序列，并设 $x_0 \in X$。如果 $\lim_{k\to\infty} d(x_k, x_0) = 0$，我们就说 $\{x_k\}$ 收敛到 $x_0$，并记作 $\lim_{k\to\infty} x_k = x_0$ 或 $x_k \to x_0$。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 定义 13.15 是全章最重要的归约装置：空间中序列收敛 $x_k\to x_0$，**定义就是实数序列 $d(x_k,x_0)\to0$**。它把任意 metric space（度量空间）里陌生的收敛问题，一步译回你最熟的实数列极限——这正是 CLRS 式归约：把新问题的可解性压到旧问题上，度量 $d$ 就是那台"翻译机"。代价是要记住两点。一是**收敛是空间连同 limit point（极限点）的整体性质**：序列必须在某点收敛， limit point（极限点）必须落在空间里（教材在 subspace（子空间）与多项式空间两处的注给出范本：$(0,1)$ 里 $1/n$ 不收敛，因为 $0\notin(0,1)$；$P[0,\tfrac12]$ 里几何级数部分和 $s_n(t)=\sum_{k=0}^{n}t^k=(1-t^{n+1})/(1-t)$ 在 $[0,\tfrac12]$ 上一致收敛到 $1/(1-t)$——尾差 $t^{n+1}/(1-t)\le(1/2)^n$，因为 $t\le1/2$ 时 $1-t\ge1/2$，一个与 $t$ 无关的量控制住整个区间——但 $1/(1-t)$ 不是多项式，故该序列在 $P[0,\tfrac12]$ 里不收敛）。二是**收敛依赖度量**：定义里明确由 $d$ 判定，换一个 $d$ 就等于换一套"哪些序列算收敛"，除非两个 metric 是 equivalent（等价）的到收敛类一致（这指向习题 13.4.9 与 13.4.12 的框架）。最有价值的即时验证是习题 13.4.6(a)：证明极限唯一。短证如下：若 $x_k\to a$ 且 $x_k\to b$， triangle inequality（三角不等式）给出 $0\le d(a,b)\le d(a,x_k)+d(x_k,b)\to0$，夹逼得 $d(a,b)=0$，再由"零距离当且仅当同点"得 $a=b$——这里 triangle inequality（三角不等式）与恒等公理缺一不可。

---

由 metric space（度量空间）中序列收敛的这个定义方式可以清楚地看到，在 $\mathbb{R}$ 中（配以通常度量）的收敛，正是我们迄今所研究的收敛概念本身。那么在其他 metric space（度量空间）中，哪些序列会收敛呢？

接下来的几个例子以及部分习题将对这一点加以阐明。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.4, p.548</span>
**例 13.16**：设 $\{x_n\}$ 是 $\mathbb{R}^2$ 中配备以例 13.4 的通常度量后的一个点序列。我们怎样才能识别出，序列 $\{x_n\}$ 何时收敛到某个点 $z \in \mathbb{R}^2$？我们回忆一下，这指的是

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.16 给出一个可命名的模板——**坐标化—夹逼论证**。目标是把 $d_2(x_n,z)\to0$ 等价地拆成每个坐标收敛。手段是写出上下夹住的两串不等式：记 $u=|a_n-c|$、$v=|b_n-d|$，则 $u\le d_2(x_n,z)\le u+v$（$v$ 同理）。左边 $u\le d_2$ 说明 $d_2\to0$ 时每个坐标差被压着趋于 0，即 $d_2$-收敛 $\Rightarrow$ 逐坐标收敛；右边 $d_2\le u+v$ 说明逐坐标收敛时 $d_2$ 被夹着趋于 0，即逐坐标收敛 $\Rightarrow d_2$-收敛。两次夹逼一合，等价性到手。这套论证的几何实质是：欧氏距离 $\sqrt{u^2+v^2}$ 被两个坐标差及其和从两侧夹住，三者同趋于零。这个模板只对乘积结构空间成立：$\mathbb R^n$ 与例 13.16 能这么拆，是因为坐标差精确控制着欧氏距离。习题 13.4.3/13.4.4 立刻反将一军：在 $\ell_2$ 里逐坐标收敛**不足以保证** $d_2$-收敛——标准单位向量 $e_n$（第 $n$ 个坐标是 1）逐坐标都趋于 0，但 $d_2(e_n,0)=1$ 不趋于 0；也可构造前 $n$ 个坐标各为 $1/\sqrt n$ 的序列，让 $n$ 个"小尾巴"累积出 1 的距离。但在 Hilbert 立方体 $H=\{(x_k):|x_k|\le1/k\}$ 里又成立了：坐标被 $1/k$ 快速压缩，第 $K$ 项以后的尾差平方和 $\sum_{k>K}4/k^2$ 可以被 $K$ 控制得任意小，前 $K$ 个坐标再用有限维夹逼，于是逐坐标收敛推出 $d_2$-收敛。这是维度从有限到无穷的第一道真正门槛，也是后面 compactness（紧致性）与坐标压缩思想的预告。

---
```math
d_2(x_n, z) \to 0,
```
其中 $d_2$ 是 $\mathbb{R}^2$ 中的通常度量。

了解这一收敛等价于逐坐标的 coordinate-wise convergence，是颇有教益的。若我们把坐标写出
```math
x_n = (a_n, b_n), \quad z = (c, d),
```
那么我们很容易验证，上述收敛恰好当常义序列 $\{a_n\}$ 与 $\{b_n\}$ 分别收敛到 $c$ 与 $d$ 时发生。事实上只需观察
```math
|a_n - c| \le d_2(x_n, z) \le |a_n - c| + |b_n - d|
```
与
```math
|b_n - d| \le d_2(x_n, z) \le |a_n - c| + |b_n - d|
```
这一点就变得显然了。（这一命题在空间 $\mathbb{R}^n$ 中的一般版本，见定理 11.15。）$\square$

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.4, p.548</span>
**例 13.17**：在空间 $M[a, b]$（例 13.11）中，收敛即归结为我们曾在第 9 章称之为 uniform convergence（一致收敛）的概念。要看出这一点，请注意对 $f, g \in M[a, b]$，

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.17 应作为向第 9 章（函数列与函数项级数）的一次精确回访来读。设 $X$ 为 $[a,b]$ 上的连续（或至少是有界）函数全体，赋以 sup metric（上确界度量）$d(f,g)=\sup_{a\le t\le b}|f(t)-g(t)|$，则 $d(f_k,g)\to0$ 的 $\varepsilon$-$N$ 展开是：对每个 $\varepsilon>0$，存在 $N$，使 $k\ge N$ 时对所有 $t\in[a,b]$ 同时成立 $|f_k(t)-g(t)|<\varepsilon$。这正是你已在第 9 章学过的一致收敛（uniform convergence，见 TBB §9.3 与习题 9.3.12 的刻画），一字不差。机制在于 $\sup$ 是全局量：它在所有点 $t$ 上一并把差距压下去，使逼近误差在全区间由一个与位置无关的数 $\varepsilon$ 控制，这就是"一致"的本意。对照之下，pointwise convergence（逐点收敛）只要求对每个固定的 $t$、每个 $\varepsilon$，存在可以依赖 $t$ 的 $N$；各点误差各自趋于零，但快慢可以没有任何统一节奏。经典例子 $f_k(t)=t^k$（$0\le t\le1$）逐点趋于 $g$（$t=1$ 处为 $1$，其余点为 $0$），但 $\sup|f_k-g|=1$ 不趋于零，故不 uniform convergence（一致收敛）；几何上，函数在 $t=1$ 附近隆起一个越来越窄而高度始终为 $1$ 的"尖坡"。现在第 13 章给了你一个更漂亮的视角：一致收敛（uniform convergence）不再是一个悬空的"加强版"定义，而是函数空间在某个具体度量下的距离趋于零，从而被统一进"度量→距离→极限"的机器。反过来也要警惕：同一底集换一个度量，收敛含义就改变。若换成积分度量 $e(f,g)=\int_a^b|f(t)-g(t)|\,dt$，$e(f_k,g)\to0$ 只表示平均误差趋于零，即平均收敛（$L^1$ convergence），它允许个别点出现越来越窄的尖峰，因而推不出 uniform convergence（一致收敛）；反之， uniform convergence（一致收敛）因误差有全局上界，必推出 $L^1$ 收敛。把例 13.11、例 13.14、例 13.17 与习题 13.4.13 串起来，便是函数空间里"度量决定收敛"的完整闭环：先选定距离，才有资格谈逼近；第 9 章那些与 uniform convergence（一致收敛）绑定的事实（连续函数列的一致极限连续、积分与极限可交换等）本质上是这个特定度量 $d$ 下的定理，换一个 $d$，前提就被抽走。

---
```math
d(f, g) = \sup_{a \le t \le b} |f(t) - g(t)|.
```
于是 $d(f_k, g) \to 0$ 当且仅当
```math
\sup_{a \le t \le b} |f_k(t) - g(t)| \to 0.
```
我们曾在（习题 9.3.12 中）看到，这一条件刻画了 uniform convergence（一致收敛）。$\square$



## p548 第 13 章 度量空间（Metric Spaces）


<!-- page 565: 书页 549, §13.4 Convergence（收敛） -->
> <span style="color:#7f8c8d;"> p 549 ｜ §13.4 Convergence（收敛）</span>

> <span style="color:#7f8c8d">书页 549 · §13.4 Convergence（收敛序列）</span>


<span style="color:#1e8449;font-weight:bold;">[note] Note（注）：</span>

收敛的**definition**（定义）蕴含着：序列的**limit**（极限）必为该空间中的一点。

因此，举例来说，序列 $1/n$ 在 $\mathbb{R}$ 中、或在其**subspace（子空间）** $[0,1]$ 中收敛到 $0$，但在 subspace（子空间） $(0,1)$ 中并不收敛，因为 $0$ 不是 $(0,1)$ 的点。

类似地，若 $x_n(t) = 1 + t + \cdots + t^n$，则在空间 $M\bigl[0,\tfrac{1}{2}\bigr]$ 或 subspace（子空间） $C\bigl[0,\tfrac{1}{2}\bigr]$ 中 $x_n \to x_0$，其中 $x_0(t) = \dfrac{1}{1-t}$。

但它在 subspace（子空间） $P\bigl[0,\tfrac{1}{2}\bigr]$（$[0,\tfrac12]$ 上的**polynomials**（多项式）之集）中并不收敛，因为函数 $x_0$ 不是多项式。

---

> <span style="color:#7f8c8d">*（本页含习题 13.4.1–13.4.6(a)，按约定跳过、不翻译。）*</span>








---

<!-- page 566: 书页 550, §13.4 Convergence（收敛）, Problems -->
> <span style="color:#7f8c8d;"> p 550 ｜ §13.4 Convergence（收敛）, Problems</span>

> <span style="color:#7f8c8d">书页 550 · 第 13 章 Metric Spaces（度量空间）</span>

> <span style="color:#7f8c8d">*（本页含习题 13.4.6(b)(c)–13.4.13，按约定跳过、不翻译。）*</span>









---

> <span style="color:#7f8c8d">*（书页 549–550 正文结束。）*</span>



<!-- page 567: 书页 551, §13.4 Convergence（收敛）, Problems -->
> <span style="color:#7f8c8d;"> p 551 ｜ §13.4 Convergence（收敛）, Problems</span>

> <span style="color:#7f8c8d">书页 551 — §13.4 Convergence（收敛）习题区收尾</span>

> <span style="color:#7f8c8d">*（本页整页为 §13.4 节（收敛 Convergence）的习题区（Exercises 13.4.14–13.4.18），按约定跳过，不翻译、不收录。）*</span>

> <span style="color:#7f8c8d">*（本页含习题 13.4.14–13.4.18，按约定跳过、不翻译。）*</span>

> <span style="color:#7f8c8d">*（以上习题按约定跳过，全书习题均不翻译、不收录。）*</span>

---

<!-- page 568: 书页 552, §13.5 Sets in a Metric Space（度量空间中的集合） -->
> <span style="color:#7f8c8d;"> p 552 ｜ §13.5 Sets in a Metric Space（度量空间中的集合）</span>

## p552 <span style="color:#c0392b;">§13.5 度量空间中的集合（Sets in a Metric Space）</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> §13.5 的这一排定义，本质上是把你早已在 $\mathbb{R}$（TBB 第 4 章，尤其 §4.2–§4.4）和 $\mathbb{R}^n$（TBB §11.2–§11.3）里学过的词汇，原封不动地搬到任意 metric space（度量空间） $X$ 上，唯一的改动是把 $|x-y|$ 或欧氏距离换成抽象度量 $d$。纲领只有一条：把开球（open ball）$B(x_0,r)=\{x\in X:d(x_0,x)\lt r\}$ 当作唯一的"原子"，其余概念都从它生长出来——open set（开集）是每点都能被一个小球完全垫住的集合；闭集（closed set）是补集为 open set（开集）的集合；邻域（neighborhood）是含 $x$ 的 open set（开集）；内点（interior points）与 interior point/interior（内部）用"存在一个小球整个落在集合内"定义；聚点（point of accumulation）用"每个邻域都含 $A$ 中无穷多点"定义；孤立点（isolated point）则要求有一个只含该点自身的小球；闭包（closure）是集合与其 limit point（聚点）的并。这一体系与 TBB 第 11 章用欧氏球界定 $\mathbb{R}^n$ 开 closed set（闭集）的做法完全平行，只是半径判据换成了抽象的 $d$。术语上请注意：聚点（limit point）的定义措辞是"每个邻域含 $A$ 的无穷多点"，它与"每个去心邻域都含 $A$ 的点"在 metric space（度量空间）中等价（不断缩小半径即可），本书措辞更贴近第 4 章；中译建议统一沿用" limit point（聚点）"而不用" limit point（极限点）"，以免与序列极限混淆（glossary 已如此建议）。这块地基直接服务后续：开集（open set）导出 open cover（开覆盖），$X$ compact（紧致）定义为每个 open cover（开覆盖）有 finite subcover（有限子覆盖），于是你在第 4 章（$\mathbb{R}$）与第 11 章（$\mathbb{R}^n$）学过的 compactness（紧致性）、Bolzano–Weierstrass 性质，将在 §13.12 换上 metric space（度量空间）的抽象外衣重建。最后把 CSAPP（Computer Systems: A Programmer's Perspective，计算机系统导论）的浮点比喻说精确：开球（open ball） $B(x,\varepsilon)$ 就是把"两个对象在误差 $\varepsilon$ 内不可区分"这条判据形式化；CSAPP 第 2 章用 machine epsilon（机器精度）刻画一次舍入的一致误差界，本质上就是在某个具体度量下画半径为 $\varepsilon$ 的球。换一个度量，等于换掉"足够接近"的判据，后续收敛与连续的结果自然跟着变。

本节使用以下记号与背景：$X$ 之前已是指配了 metric（度量）$d$ 的非 empty set（空集）合 $X$；$d$ 也写作 distance function（距离函数）。为发展收敛（convergence）的概念，我们需要把第 3 章中针对 $\mathbb{R}$、第 11 章中针对 $\mathbb{R}^n$ 所讨论的一些概念 extend（推广）到任意 metric space（度量空间）之上。作为起步，你也许希望在 $\mathbb{R}^2$ 中绘制图形来示意这些概念。但要获得对这些概念的切实感受，我们还必须拥有大量的例子，可参见本节末尾的习题。

下面列出本节关于 metric space（度量空间）中集合的框架性定义。

<span style="color:#2471a3;font-weight:bold;">[definition]</span>
> <span style="color:#7f8c8d;">TBB §13.5, p.552</span>
**框架定义（约定惯例）**：
> <span style="color:#7f8c8d">*（注：以下 1–13 与下一书页（553）的定义 14–17，均为原书 §13.5 逐条列出的编号定义清单，这里沿用原书编号 1–17，并非本书官方定义的编号。）*</span>

1. 对于 $x_0 \in X$ 与 $r > 0$，集合
```math
B(x_0, r) = \{x \in X : d(x_0, x) < r\}
```
称为以 $x_0$ 为中心、以 $r$ 为半径的 **open ball**（open ball（开球））。（§13.5 核心定义句）

2. 集合
```math
B[x_0, r] = \{x \in X : d(x_0, x) \le r\}
```
称为以 $x_0$ 为中心、以 $r$ 为半径的 **closed ball**（closed ball（闭球））。<span style="color:#7f8c8d">（核心定义句）</span>

3. 若对每个 $x_0 \in G$ 均存在 $r > 0$ 使得 $B(x_0, r) \subset G$，则称集合 $G \subset X$ 为 **open set**（open set（开集））。<span style="color:#7f8c8d">（核心定义句—— open set（开集）由 open ball（开球）刻画）</span>

4. 若集合 $F \subset X$ 的 complement（补集）$X \setminus F$ 是 open set（开集），则称 $F$ 为 **closed set**（closed set（闭集））。<span style="color:#7f8c8d">（核心定义句—— closed set（闭集）为补集开者）</span>

5. 对于非 empty set（空集）合 $E$，$E$ 的 **diameter**（diameter（直径））是数
```math
\sup\{d(x, y) : x, y \in E\},
```
该量可能为无穷大。<span style="color:#7f8c8d">（核心定义句）</span>

6. 若非 empty set（空集）合 $E$ 满足 $\sup\{d(x, y) : x, y \in E\}$ 有限（即集合 $E$ 具有有限的直径），则称 $E$ 为 **bounded**（有界）。<span style="color:#7f8c8d">（核心定义句——有界即 diameter（直径）有限）</span>

7. $x_0$ 的一个 **neighborhood**（邻域）是任何包含 $x_0$ 的 open set（开集） $G$。<span style="color:#7f8c8d">（核心定义句）</span>

8. 若 $G = B(x_0, \varepsilon)$，我们称 $G$ 为 $x_0$ 的 **$\varepsilon$-邻域**（$\varepsilon$-neighborhood）。<span style="color:#7f8c8d">（核心定义句）</span>

9. 若 $x_0$ 具有一个被 contained（包含）在 $A$ 中的邻域，则称点 $x_0$ 为集合 $A$ 的一个 **interior point**（interior points（内点））。<span style="color:#7f8c8d">（核心定义句）</span>

10. 集合 $A$ 的 **interior**（内部）由 $A$ 的所有 interior points（内点）组成，记作 $A^\circ$，有时也记作 $\mathrm{int}(A)$。<span style="color:#7f8c8d">（核心定义句）</span>

11. 若 $x_0$ 的 neighborhood（每个邻域）中都含有 $A$ 的无穷多个点，则称点 $x_0 \in X$ 为 $A$ 的一个 **point of accumulation（聚点）**。<span style="color:#7f8c8d">（核心定义句）</span>

12. 集合 $A$ 的一个 **isolated point**（isolated points（孤立点））是这样一个点 $x_0$：它有一个邻域 $G$，使得 $G \cap A = \{x_0\}$。<span style="color:#7f8c8d">（核心定义句）</span>

13. 集合 $A$ 的 **closure**（closure（闭包））$\overline{A}$ 由所有属于 $A$ 或为 $A$ 的 limit point（聚点）的点组成。<span style="color:#7f8c8d">（核心定义句）</span>

这些定义把第 5 章与第 11 章中关于 open set（开集）、 closed set（闭集）、邻域、内部、 limit point（聚点）、 isolated points（孤立点）与 closure（闭包）的概念统一到任意 metric space（度量空间） $X$ 之中，为后续建立收敛刻画提供框架基础。



<!-- page 569: 书页 553, §13.5 Sets in a Metric Space（度量空间中的集合） -->
> <span style="color:#7f8c8d;"> p 553 ｜ §13.5 Sets in a Metric Space（度量空间中的集合）</span>

> <span style="color:#7f8c8d">书页 553 — §13.5 Sets in a Metric Space（度量空间中的集合）· 框架定义收尾 + 例 13.18</span>

## p553 距离到集合、稠密、无处稠密（框架定义 14–17）

继续上面框架定义的清单，另给出四项定义。

> <span style="color:#7f8c8d">*（注：以下定义 14–17 与上一页（书页 552）的框架定义 1–13，均为原书 §13.5 逐条列出的编号定义清单，这里沿用原书编号 1–17，并非本书官方定义的编号。）*</span>

<span style="color:#2471a3;font-weight:bold;">[definition]</span>
> <span style="color:#7f8c8d;">TBB §13.5, p.553</span>
**框架定义（续）**：

14. **边界（boundary）点**（boundary point）：$A$ 的一个 boundary（边界）点是这样的点 $x_0$：$x_0$ 的 neighborhood（每一个邻域）中既至少含有 $A$ 的一个点，又至少含有 complement（补集）$X \setminus A$ 的一个点。<span style="color:#7f8c8d">（核心定义句—— boundary（边界）点处处同时接触集合与其外部）</span>

15. 设 $A$ 与 $B$ 是 $X$ 的子集。若 $A \supset B$，或者等价的、以 $B$ 中任一点为中心的每一个 open ball（开球）都含有 $A$ 的一个点，则称 $A$ 在 $B$ 中 **dense**（稠密）。（注意：这并不要求 $A$ 是 $B$ 的子集。）若 $A = X$，我们干脆称 $A$ 是稠密的。<span style="color:#7f8c8d">（核心定义句——稠密以 open ball（开球）交叠刻画）</span>

16. 度量空间（metric space） $X$ 中的集合 $A$ 称为（在 $X$ 中）**nowhere dense**（nowhere dense（无处稠密）），若每一个 open ball（开球） $B(x, \varepsilon)$ 都含有另一个 open ball（开球） $B(y, \delta)$，使得 $B(y, \delta) \cap A = \emptyset$。<span style="color:#7f8c8d">（核心定义句——任一 open ball（开球）内部都含有一个避开了 $A$ 的开球）</span>

17. 点 $x \in X$ 与**非空**集合 $A \subset X$ 之间的 **distance**（距离）定义为
```math
\mathrm{dist}(x, A) = \inf\{d(x, y) : y \in A\}
```
> <span style="color:#7f8c8d">（核心定义句——点到集距离即到集合内各点距离的下确界）</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 到集合的距离 $\mathrm{dist}(x,A)=\inf\{d(x,y):y\in A\}$ 之所以用 infimum（下确界）而不用 minimum（最小值），是刻意为之：距离值集合 $\{d(x,y):y\in A\}$ 是 $\mathbb{R}$ 的非空子集，由实数确界原理，其下确界总存在；而最小值只有当某个 $y\in A$ 恰好实现这个最短距离时才存在。例如在 $\mathbb{R}$ 中取 $A=(0,1)$、$x=0$，则 $\mathrm{dist}(0,A)=\inf\{y:0\lt y<1\}=0$，但没有任何 $y\in A$ 与 $0$ 的距离等于 $0$，故最小值不存在。这个 $\inf$ 手法是把你"到集合距离必取到最近点"的离散直觉延拓到一般集合时的保险装置，之后在泛函分析、逼近论里还会反复出现；顺带记住一条判据：$\mathrm{dist}(x,A)=0$ 当且仅当 $x$ 属于 $A$ 的 closure（闭包）。稠密的定义同样值得从第一性原理读：$A$ 在 $B$ 中 dense（稠密），是说以 $B$ 中任一点为中心的 open ball（开球）都碰到 $A$，等价于 $B\subset\overline{A}$。它并不要求 $A$ 把 $B$"填满"，也不要求 $A=B$；稠密性不是大小概念——既不是基数大小，也不是长度大小——而是分布概念。典型样本：$\mathbb{Q}$ 在 $\mathbb{R}$ 中稠密，但 $\mathbb{Q}$ 可数、测度为零；这正是 TBB §6.2（稠密集）与 §6.8（零测度集）两个看似矛盾的性质可以并存的例子。把无处稠密（nowhere dense）并排看会更清楚：$A$ nowhere dense（无处稠密）指 $\overline{A}$ 没有 interior points（内点），即每个 open ball（开球）里都能再找到一个完全避开 $\overline{A}$ 的子 open ball（开球）；Cantor 集在 $\mathbb{R}$ 中 nowhere dense（无处稠密），而它被挖去的开区间的并集却稠密于 $[0,1]$——稠密与 nowhere dense（无处稠密）争夺的正是 open ball（开球）内部是否还能掏出"空腔"。这把 §13.13 Baire 纲定理的种子埋下了：第一纲（first category）集定义为可数个 nowhere dense（无处稠密）集的并，Baire 纲定理说 complete metric space（完备度量空间）自己不会是 first category（第一纲）的。到泛函分析里，$\mathrm{dist}(x,A)$ 在 Hilbert 空间、$A$ 为闭线性 subspace（子空间）时升级为到该 subspace（子空间）的正交投影距离；这与线性代数（Strang, Introduction to Linear Algebra）里你在 $\mathbb{R}^n$ 中计算点到 subspace（子空间）最短距离（最小二乘的几何版）是同一机制。

---

你一定已经注意到，我们给出的诸如 open set（开集）、closed set（闭集）、limit point（聚点）等等这些概念的**定义**，与早先在 $\mathbb{R}$ 中、在 $\mathbb{R}^n$ 中给出的相应定义完全类似。（定义框架在一般 metric space（度量空间）中延续）

因而毫不足怪：在 $\mathbb{R}$ 中关于这些概念的许多 elementary relations（基本关系），都原样搬到任意 metric space（度量空间）上来成立。（$\mathbb{R}$ 中的关系可平移至一般度量空间）

我们把其中一些比较重要的关系，放到本节末尾的 exercises（习题）中去突出强调。

我们来看几个例子。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 请注意， open ball（开球）、 open set（开集）、 closed set（闭集）、 limit point（聚点）、 closure（闭包）这一串定义，几乎是逐字地把第 4 章里 $\mathbb{R}$ 的定义与第 11 章里 $\mathbb{R}^n$ 的定义照搬到一般 metric space（度量空间），唯一的替换是把 $|x-y|$（或欧氏距离）换成抽象的 $d(x,y)$。这是数学中把具体对象上已证成的定理提升为抽象定理的经典操作，其合法性来自一次"逐行审计"：检查证明里是否只用到了度量公理——非负性、 symmetry（对称性）、 triangle inequality（三角不等式），以及 $d(x,y)=0\Leftrightarrow x=y$——而没有借用 $\mathbb{R}$ 的其它结构。凡是通过审计的论证自动获得 metric space（度量空间）版本，无需重写。具体地说，第 2 章里只靠 $\varepsilon$-$\delta$ 与 triangle inequality（三角不等式）的序列收敛论证、第 4 章里只靠距离的开 closed set（闭集）论证，都在此列；例如数列极限的唯一性只用 triangle inequality（三角不等式），故对一切 metric space（度量空间）成立。反之，凡是借用了 $\mathbb{R}$ 的加法、乘法、序或确界原理的结果（如确界定理、单调收敛定理、代数极限定理中依赖乘法的部分），就不能原样平移，因为一般 metric space（度量空间）里没有加法、乘法与序。这一刀切下去，恰好划出两类性质：只用距离就能定义和证明的，属于后面要学的 topological property（拓扑性质）的胚胎；必须依靠 $\mathbb{R}$ 特殊结构的，则留在实分析内部。你在第 11 章其实已经演练过同一套路：§11.2 用欧氏距离、§11.3 用欧氏球建立 $\mathbb{R}^n$ 的拓扑，只是把 $\mathbb{R}$ 换成 $\mathbb{R}^n$；现在 §13.5 把 $\mathbb{R}^n$ 再换成任意 metric space（度量空间） $X$，路径完全一致。理解了这个"换底集、只留度量"的操作，后续 homeomorphism（同胚）为什么只保持 open set（开集）而不保持距离数值，也就顺理成章了。

---

## p553 例 13.18（离散空间）

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.18（离散空间）是你第一次见到 metric space（度量空间）可以和 $\mathbb{R}$ 在结构上如此"普通地不同"。取 $d(x,x_0)=1$（$x\ne x_0$），则每个 singleton set（单点集） $\{x_0\}$ 本身就是 open ball（开球） $B(x_0,1)=\{x:d(x_0,x)<1\}$，于是 singleton set（单点集）开；任意集合是 singleton set（单点集）的并，故每个集合都开；再取补，每个集合又都闭。每一点都是孤立点（isolated point），因为以它为中心、半径 $1$ 的球里只有它自己；因此全空间没有聚点（accumulation point）——对任意点 $x$ 和任意集合 $A$，删去 $x$ 后的球 $B(x,1)\setminus\{x\}$ 是 empty set（空集）， limit point（聚点）定义永远落空。$X$ 唯一的 dense subset（稠密子集）就是 $X$ 自身：若 $A$ 稠密，则每个单点 open ball（开球） $\{x\}$ 都必须与 $A$ 相交，所以每个 $x$ 都在 $A$ 中。这些结论初看与直觉相抵触，但逐条代回 open set（开集）、 limit point（聚点）、稠密的定义，句句为真；抵触感恰恰来自你潜意识里把 $\mathbb{R}$ 的连续性当成了 metric space（度量空间）的必备品。第一性原理的教训是：在 discrete metric（离散度量）下，每个点被距离 $1$ 拉开是合法的，孤立不是病态，而是另一类 metric space（度量空间）的常态。离散空间因此成为一块试金石：凡在 $\mathbb{R}$ 中成立、在离散空间失效的命题，其证明必借用了 $\mathbb{R}$ 的特殊结构而非纯度量公理；例如"非空 open set（开集）不可数""每个有界序列有收敛子列"在离散空间都垮掉（离散空间中序列收敛当且仅当最终常值）。另一个值得钉死的现象是 open ball（开球） closure（闭包）与 closed ball（闭球）：在 $\mathbb{R}$ 中总有 $\overline{B(x,\varepsilon)}=B[x,\varepsilon]$，但在离散空间中 $B(x,1)=\{x\}$，其 closure（闭包）仍是 $\{x\}$，而 closed ball（闭球） $B[x,1]=\{y:d(x,y)\le1\}=X$，两者差得最远（例 13.18 第 (11) 款正是此意）。把 CSAPP（Computer Systems: A Programmer's Perspective，计算机系统导论）的比喻说精确：同一底层硬件可以承载不同的 ISA（指令集架构）抽象，改接口就改变上层可见行为；同样，同一底集 $X$ 配上不同度量，等于改了"邻域"这台机器的接口，上层的收敛、连续、稠密行为随之改变。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.5, p.553</span>
**例 13.18（离散空间）**：设 $X$ 是任意非 empty set（空集）合，令 $(X, d)$ 为离散空间（discrete space，见例 13.3）。设 $x_0 \in X$ 是空间中任一点。你应当自行验证下面每一句话都是真的。

1. $B(x_0, 1) = \{x_0\}$；
2. $X$ 中每一点都是 **isolated point**（isolated points（孤立点））；
3. $B[x_0, 1] = X$；
4. 每一个集合既开又闭（both open and closed）；
5. $X$ 是 **bounded**（有界）的；
6. 每个包含 $x_0 \in X$ 的集合，都是 $x_0$ 的一个邻域；
7. $x_0$ 的每一个 $\varepsilon$-邻域，要么是 $\{x_0\}$，要么是 $X$；
8. 对每一个集合 $A \subset X$，内部 $A^\circ = A = \overline{A}$，且 $A$ 没有 boundary points（边界点）；
9. $X$ 没有 accumulation points（聚点）；
10. $X$ 唯一的 dense（稠密）子集就是 $X$ 本身；
11. 开球（open ball） $B(x, \varepsilon)$ 的 closure（闭包），未必是 closed ball（闭球）$B[x, \varepsilon]$。

如果上述任何一句话似乎与你对 metric space（度量空间）的直觉相 contradict（抵触），务必重新研读相关的定义。

$\square$

---

<!-- page 570: 书页 554, §13.5 Sets in a Metric Space（度量空间中的集合） -->
> <span style="color:#7f8c8d;"> p 554 ｜ §13.5 Sets in a Metric Space（度量空间中的集合）</span>

> <span style="color:#7f8c8d">书页 554 — §13.5 例 13.19（Cantor 集子空间）与例 13.20（$C[a,b]$ 上确界度量开球）</span>

## p554 例 13.19（Cantor 集子空间）

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.19 把 Cantor 集 $K$ 与被挖去的开区间的中点集 $S$ 拼成 subspace（子空间） $X=K\cup S$，造出一个奇特的 metric space（度量空间）。先回忆 Cantor 集（TBB §6.5）：它由 $[0,1]$ 不断挖去中间三分之一的开区间得到，剩下的 $K$ 是 closed set（闭集）、没有 isolated points（孤立点）（即完全集 perfect set）、不可数（基数为连续统 $\mathfrak{c}$）且测度为零（§6.8）。现在把每次挖掉的开区间 $(a_k,b_k)$ 的中点 $m_k=(a_k+b_k)/2$ 全部收集成 $S$。在 $X$ 中，每个 $m_k$ 到 $K$ 和其余 $S$ 点的最近距离至少是 $(b_k-a_k)/2$，于是 $B(m_k,(b_k-a_k)/2)\cap X=\{m_k\}$，故 $S$ 在 $X$ 中是开的，且每点孤立；另一方面，$K$ 的每一点附近都有长度趋于零的挖去区间，其中点随之逼近该点，故 $S$ 在 $X$ 中稠密。于是同一空间里出现两副面孔：$K$ 闭、无 isolated points（孤立点）、不可数；$S$ 开、全由 isolated points（孤立点）组成、可数却稠密。第一性原理的洞察是：孤立点（isolated points）与 limit point（聚点）不是集合"天生"的标签，而是相对于它所在的 metric space（度量空间）而言的属性。同一个中点 $m_k$，在 $X$ 中是 isolated points（孤立点）；把它放回 $\mathbb{R}$，它周围挤满实数，立刻不再是 isolated points（孤立点）。这与你在第 4 章分析 $S=\{1/k:k\in\mathbb{N}\}$ 的结构互为镜像：那里每点孤立，唯一的 limit point（聚点） $0$ 在集合之外；这里 isolated points（孤立点）集 $S$ 的 limit point（聚点）集合恰是与它不交的 Cantor 集 $K$，把"孤立 + 稠密"的纠缠推到连续统规模。最后它给 §13.6.2 的 homeomorphism（同胚）一个预告：度量空间（metric space）关心的不是集合的"具体面貌"（点是谁、坐标是什么），而是谁在谁附近、谁孤立、谁稠密这些由 open set（开集）表达的关系；孤立与否、稠密与否都由 open set（开集）结构决定，因此在 homeomorphism（同胚）下被保持，但一旦把 $X$ 换一个更大的空间嵌入，同一个点集的面貌就不同了。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.5, p.554</span>
**例 13.19（Cantor 集子空间）**：设 $K$ 是把 **Cantor 集**（Cantor set）看作 $[0, 1]$ 的一个 subspace（子空间）所得的集合。设 $\{(a_k, b_k)\}$ 是 $K$ 的 complementary intervals（补区间）构成的序列，并令 $S$ 由这些区间的 **midpoints**（中点）组成。（构造空间背景）

对我们的 metric space（度量空间）而言，取 $X = K \cup S$，并配备通常的 usual real metric（实度量）。

1. $S$ 中每一点都是 isolated（孤立）的，而 $K$ 中没有任何点是孤立的；
2. $K$ 是 closed（闭集）；
3. $S$ 是 open（开集）；
4. $\overline{S} = X$，故 $S$ 是 **dense**（稠密）的；
5. $S$ 的每个子集都是 open set（开集）。

同样，请务必逐一核对这些论断。

$\square$

---

## p554 例 13.20（$C[a,b]$ 上确界度量开球）

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.20 把以函数 $f$ 为中心的 open ball（开球） $B(f,\varepsilon)$ 几何化为夹在两条曲线 $f-\varepsilon$ 与 $f+\varepsilon$ 之间的一条函数带（图 13.2）。这是你第一次把 open ball（开球）从 $\mathbb{R}^n$ 中圆盘/球的直觉迁移到 $C[a,b]$ 这类无穷维函数空间，值得钉牢：$g\in B(f,\varepsilon)$ 当且仅当对所有 $t\in[a,b]$ 同时有 $|g(t)-f(t)|<\varepsilon$，即 $d_{\sup}(f,g)<\varepsilon$。这正是第 9 章 uniform convergence（一致收敛）的几何化身：整条 $g$ 的图像被夹在宽 $2\varepsilon$ 的带子里，不允许任何一点越界。第一性原理的洞察是：上确界度量（sup metric）捕捉的是"全区间同时接近"——误差由一个与位置无关的数 $\varepsilon$ 统一控制；而点态收敛（pointwise convergence）只要求每个 $t$ 各自接近，允许某些点的误差在别的点已经很好时仍然很大。这正是 $C[a,b]$ 上 uniform convergence（一致收敛）与 pointwise convergence（逐点收敛）的本质分歧。闭球（closed ball） $B[f,\varepsilon]$ 的 boundary（边界）点则要求整条带子闭合（不等式取 $\le$），并且至少有一点贴到上界 $f+\varepsilon$ 或下界 $f-\varepsilon$；开 closed ball（闭球）在函数空间里如此敏感，正是因为"全区间一致受控"这种全局条件容不得半点松动。与 CSAPP（Computer Systems: A Programmer's Perspective，计算机系统导论）的呼应可以讲精确：第 2 章用 machine epsilon（机器精度）给出一次舍入的一致相对误差界——它同时约束所有可表示数，而不是对某个数单独成立；这与 $B(f,\varepsilon)$ 要求全区间误差被同一个 $\varepsilon$ 管住是同一思想。这个度量选择还有后续后果：稍后的例 13.32 会看到，在 sup 度量下积分算子 $S(f)(x)=\int_a^x f(t)\,dt$ 连续（误差最多被区间长度 $(b-a)$ 放大），而微分算子 $D(f)=f'$ 不连续（把微小的高频振荡放大成巨大斜率）；直观上说，积分是误差的"平滑器"，微分是高频误差的"放大器"。

<span style="color:#2471a3;font-weight:bold;">[figure]</span>

![图 13.2](data:image/png;base64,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9cXExAghVq5cqbsXAACAYYRACgBgGoGUL2ltbf3jH/941VVXGUHSlVde+eKLL+bl5dlstvO4WnV1dUxMzI9//OOLLrrIuODo0aPl9RsbG13euas0NDQEBgYKIfbv36+7FwAAgOGCQAoAYBqBlG9wOBwJCQnXXHONkRzdddddSUlJrtq51tjYGBYWFhAQYFz8kksuefnllysqKlxycZcrLCwUQoSEhJw6dUp3LwAAAMMCgRQAwDQCKR9QUlJyzz33GGnRAw88sHPnTndUcTqd27dvf/zxx41CF1544YwZM1pbW91Rayhkn0lJSUKIBQsW2O123e0AAAD4PgIpAIBpBFJerb29/T//8z8vvPBC4x15ycnJTqfT3UXlp+XZZ581io4dO3bevHkOh8PdRU3p7OwMDw8XQmzatEl3LwAAAL6PQAoAYBqBlPdaunTp1772NeNhpddee629vV1l9dLS0smTJxtPS91xxx2FhYUqq59VRUWFEMJisVRXV+vuBQAAwMcRSAEATCOQ8kZ2u/3NN980wqC77767uLhYSxtOp3Px4sXXXnut0cnzzz/f1NSkpZMvlJ2dLYSIiorq6enR3QsAAIAvI5ACAJhGIOV1Ojo6pk6damRAgYGB2rfLGdsGjTfxXX755YsWLdLbzxmDg4NxcXFCiNTUVN29AAAA+DICKQCAaQRS3qWysvKWW26Rt+yyyy5buXKl7nb+T2lp6X333WfEZG+++ebg4KDujv6upaUlODhYCLFnzx7dvQAAAPgsAikAgGkEUl5k69at11xzjbxf8q7t27dPdzuf53Q64+PjR4wYITt85JFH2tradHf0d3v37hVCBAUFtbS06O4FAADANxFIAQBMI5DyFgsWLLj44ovlzbrvvvuam5t1t/Oltm/fbpwqNX78+MOHD+tu5+/S0tKEEHFxcR7y3BYAAICPIZACAJhGIOUV4uLijN1wL774Yl9fn+52zqKmpubWW2+V3V555ZXr16/X3c7fent7Z82aJYTIzs7W3QsAAIAPIpACAJhGIOX5UlNT/fz85G0KCwvT3cu56urqevzxx2XPsnNPaLumpsZisQghPvnkE929AAAA+BoCKQCAaQRSHm7Dhg3GqUzvvfee7l7McTqd77//vvFg1/PPP2+z2fT2U1BQIISIiIjo6urS2wkAAICPIZACAJhGIOXJioqKRo0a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)
**图 13.2**：以 $C[a, b]$ 中一个函数为中心的开球（Ball centered at a function in $C[a, b]$）。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.5, p.554</span>
**例 13.20（$C[a, b]$ 上确界度量开球）**：考虑空间 $C[a, b]$，配备**supremum metric**（sup metric（上确界度量），见例 13.10）。设 $f \in C[a, b]$，并设 $\varepsilon > 0$。

1. 开球（open ball） $B(f, \varepsilon)$ 由所有满足如下条件的连续函数 $g$ 组成：
```math
|f(t) - g(t)| < \varepsilon \quad (\forall\, t \in [a, b])
```
2. $g$ 是 $B(f, \varepsilon)$ 的一个 **boundary point**（boundary（边界）点），当且仅当对所有 $t \in [a, b]$ 都有 $|f(t) - g(t)| \le \varepsilon$，并且存在 $t_0$ 使得 $|f(t_0) - g(t_0)| = \varepsilon$。（boundary（边界）点界区间闭、且至少一点取到界）

3. 从几何上看，$g \in B(f, \varepsilon)$ 当且仅当 $g$ 的 **graph**（图象）严格地位于 $f - \varepsilon$ 与 $f + \varepsilon$ 的图象之间。（open ball（开球）几何化——图象严格夹于两条界曲线之间）

4. 类似地，$g$ 是 $B(f, \varepsilon)$ 的一个 boundary（边界）点，当且仅当 $g$ 的图象位于 $f - \varepsilon$ 与 $f + \varepsilon$ 的图象之间，并且存在 $t_0$ 使得 $g(t_0) = f(t_0) + \varepsilon$ 或 $g(t_0) = f(t_0) - \varepsilon$。（boundary（边界）点在闭带内、且至少一处切到上界或下界）

参见图 13.2。

$\square$

---

> <span style="color:#7f8c8d">*（书页 554 余下与后续书页为 §13.5 节（度量空间中的集合）Exercises 13.5.x（习题区），按约定跳过，不翻译、不收录。）*</span>



## p554 第 13 章 度量空间 §13.5（续）

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这一段提出全章最关键的转念：同一个集合 $X$ 配两条度量 $d_1,d_2$，何时它们"本质相同"？答案是当两者诱导的 family of open sets（开集族）完全相同，即 $\mathcal{G}_1=\mathcal{G}_2$ 时，称这两个 metric 是 equivalent（等价）的。要理解为什么是 open set（开集）族而非距离数值在起决定作用，只需看两个事实：收敛序列（convergent sequence） $x_k\to x$ 的定义是"对 $x$ 的任一开邻域 $U$，最终有 $x_k\in U$"；连续性（定理 13.28）的刻画是" open set（开集）的原像是 open set（开集）"。两者都只通过 open set（开集）族说话，不关心 $d(x,y)$ 的具体大小。于是第一性原理的结论浮现：距离是更细的信息， open set（开集）族是更粗的骨架，而我们真正关心的收敛、连续等性质其实住在粗的那一层；两条度量只要骨架相同，行为就相同。这正是拓扑性质（topological property）概念的伏笔——§13.6.2 将用 homeomorphism（同胚）严格定义"两个空间长相一样"：双射且双向连续，即双向保持 open set（开集）。例 13.33 中 $d_1,d_2,d_\infty$（Minkowski 度量：曼哈顿距离、欧氏距离、最大坐标差）在 $\mathbb{R}^n$ 上给出相同 open set（开集），就是这个抽象概念的具体例证：三种距离公式数值不同，却定义同一收敛与同一连续。你也可以用 6.042J（Mathematics for Computer Science，计算机科学中的数学）里的 equivalence relation（等价关系）来组织：在固定 $X$ 上"诱导相同 open set（开集）族"是自反、对称、传递的 equivalence relation（等价关系），把全体度量划分成等价类；" homeomorphism（同胚）"则是空间之间的 equivalence relation（等价关系）（习题 13.6.20），两个 homeomorphism（同胚）的空间具有相同的 topological property（拓扑性质）。CSAPP（Computer Systems: A Programmer's Perspective，计算机系统导论）的抽象层思想在这里有精确回响：上层程序（收敛/连续）只依赖接口（open set（开集）族），不依赖实现（具体度量公式）；改实现不改接口，上层行为不变——两个不同的度量公式只要编译出同一套 open set（开集），就是同一台"拓扑机器"。

---


<!-- page 571: 书页 555, §13.5 Sets in a Metric Space（度量空间中的集合） -->
> <span style="color:#7f8c8d;"> p 555 ｜ §13.5 Sets in a Metric Space（度量空间中的集合）</span>

> <span style="color:#7f8c8d">书页 555：§13.5 Sets in a Metric Space（度量空间中的集合）</span>

## p555 度量空间中的集合（Sets in a Metric Space）（续）

假设 $X$ 是一个配有两条不同度量 $d_1$ 与 $d_2$ 的集合。

于是我们便得到两个 metric space（度量空间） $(X, d_1)$ 与 $(X, d_2)$。

一般说来，我们应当预期本节引入的这些概念在二者中会有所不同。

例如，某个集合关于其中一条 metric 可能是 bounded（有界）的或 closed（闭的），但关于另一条度量却并非如此。

不过在实践当中，这些性质之间往往会存在紧密的联系。

举例而言，可能发生这样的情况：关于 $d_1$ 为开的集合类 $\mathcal{G}_1$，恰好与关于 $d_2$ 为开的集合类 $\mathcal{G}_2$ 相同。

在此情形下，两个空间 $(X, d_1)$ 与 $(X, d_2)$ 将拥有完全相同的 class of convergent sequences（收敛序列类）。

并且，在某种我们将在 §13.6.2 中使之精确化的意义下，这两个空间是相同的。

然而一般而言，这两个空间是不同的：底集 $X$ 相同，但各自的 classes of open sets（开集类）并不相同。

于是，在一个空间中收敛的序列，在另一个空间中未必 converge（收敛）。

习题 13.4.13 与 13.5.13 为这一现象提供了重要的 illustrations（例证）。

### p555 两条度量之间的比较（Comparison Between Two Metrics）

<span style="color:#1e8449;font-weight:bold;">[note] Note（注）：</span> 这一小节提示我们：当两条度量 $d_1$ 与 $d_2$ 诱导出相同的 open set（开集）类时，二者所对应的 metric space（度量空间）在收敛行为上便不可区分；反之，若 open set（开集）类不同，则两种度量结构在本质上是不同的空间。此处所指的精确含义（subspace（子空间）结构、 convergent sequence（收敛序列）类的一致性）将在 §13.6.2 中系统阐述。习题 13.4.13 与 13.5.13 是理解上述差异的关键案例，建议重点练习。

> <span style="color:#7f8c8d">*（本页其余部分为 §13.5 习题区，含习题 13.5.1–13.5.5，按约定跳过、不翻译。）*</span>

<!-- page 572: 书页 556, §13.5 Sets in a Metric Space（度量空间中的集合）, Problems -->
> <span style="color:#7f8c8d;"> p 556 ｜ §13.5 Sets in a Metric Space（度量空间中的集合）, Problems</span>

> <span style="color:#7f8c8d">书页 556 — §13.5 习题区（续）</span>

> <span style="color:#7f8c8d">*（本页为 §13.5 习题区连续内容，含习题 13.5.6–13.5.12，按约定跳过、不翻译。）*</span>



<!-- page 573: 书页 557, §13.5 Sets in a Metric Space（度量空间中的集合）, Problems -->
> <span style="color:#7f8c8d;"> p 557 ｜ §13.5 Sets in a Metric Space（度量空间中的集合）, Problems</span>

> <span style="color:#7f8c8d">书页 557 …</span>

### p557 度量空间中的集合（Sets in a Metric Space，续）

> <span style="color:#7f8c8d">*（本页整页为 §13.5 习题区，涵盖习题 13.5.13 – 13.5.18，按约定跳过。）*</span>

<!-- page 574: 书页 558, §13.5 Sets in a Metric Space（度量空间中的集合）, Problems -->
> <span style="color:#7f8c8d;"> p 558 ｜ §13.5 Sets in a Metric Space（度量空间中的集合）, Problems</span>

> <span style="color:#7f8c8d">书页 558 …</span>

> <span style="color:#7f8c8d">*（§13.5 习题续，含习题 13.5.18(b)–13.5.21，按约定跳过。）*</span>

## p558 §13.6 函数（Functions）

我们对于函数 $f:\mathbb{R}\to\mathbb{R}$ 的极限与连续性的研究，可以通过研究把某个 metric space（度量空间）映射到另一个 metric space（度量空间）的那些函数的相同概念来加以推广。

让我们先从一些把一个 metric space（度量空间）映到另一个 metric space（度量空间）的函数的例子开始。

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.21（Example 13.21）</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.558</span>

我们定义函数 $f:\mathbb{R}^2\to\mathbb{R}$ 为：

```math
f(x_1, x_2) = \frac{x_1 x_2}{x_1^2 + x_2^2}, \qquad f(0, 0) = 0.
```

我们自然会很关心这样的函数在 $\mathbb{R}^2$ 与 $\mathbb{R}$ 配备通常的 euclidean metric（欧几里得度量）（见例 13.5）时会拥有哪些性质。

于是我们把它视为这样一个函数：定义域（domain）在一个 metric space（度量空间）中，而 range（值域）落在另一个 metric space（度量空间）中。

$\square$

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这五个例子共同完成一次视角革命：不再把积分、微分、Fourier 系数看成对单个函数施加的运算，而是把运算本身当作从一个 metric space（度量空间）到另一个 metric space（度量空间）的映射来研究。积分 $T(f)=\int_a^b f$ 把 $C[a,b]$ 映成实数，到达空间就是 $\mathbb{R}$ 配通常距离；变上限积分 $S(f)(t)=\int_a^t f$ 把函数映成函数，到达空间是连续函数空间配 $d(f,g)=\sup|f-g|$ 的 sup metric（上确界度量）；微分 $D(f)=f'$ 从 $C^1$ 映到 $C$；Fourier 正弦系数 $F(f)=\{b_k\}$ 则把函数映成数列。这里用大写字母与算子（operator）、transform（变换）之名不是偶然：它们作用的对象本身就是函数。这正是泛函分析（functional analysis）的起点——空间里的点变成了函数，而函数变成了从函数空间到函数空间的算子。在 $\mathbb{R}$ 上你只研究数到数的函数，这里要研究函数到函数、函数到数列的映射，研究对象与被研究对象同时抬升一层，但工具——度量、 open ball（开球）、连续性——原封不动。  例 13.25 的落点值得单独拆开：$F(f)=\{b_k\}$ 把一个函数编码成一列系数，Bessel 不等式 $\sum b_k^2\le \frac{2}{\pi}\int_0^\pi f^2$ 则保证这列系数落在 $\ell_2$——平方可和序列空间，即满足 $\sum x_k^2<\infty$ 的数列全体——里。这里 $b_k=\frac{2}{\pi}\int_0^\pi f(x)\sin kx\,dx$ 取的是带因子 $2/\pi$ 的正弦系数，不等式方向与常数都依赖这个约定，读的时候要留意。这条不等式不是可有可无的技术细节：$\{\sin kx\}$ 配上归一化因子 $\sqrt{2/\pi}$ 后是 $L^2[0,\pi]$ 的正交系，真正的投影坐标是 $c_k=\frac{\pi}{2}b_k$（即 $\langle f,\sin kx\rangle/\langle \sin kx,\sin kx\rangle$），Bessel 不等式 $c_k^2$ 求和不超过 $\int f^2$ 说的正是正交投影长度不超过原向量长度，与 Strang 线性代数里的 $\|Pv\|\le\|v\|$ 是同一件事；当正交系完备时等号成立，即 Parseval 等式，不过此处只需不等式。它也解释了到达空间为什么选 $\ell_2$：平方和度量累加各频率分量的能量差，逐点度量在此没有意义。连接 CSAPP 与信号处理的思路：把连续信号换成一列系数，正是变换域表示与压缩的思想源头——系数记录每个频率占多少能量，$\ell_2$ 距离则衡量各频率能量累积的差异。这也是后续把连续性、 boundedness（有界性）、 operator norm（算子范数）串成一条线时，第一次出现的具体范本。带着这层铺垫进入 13.6.1：这些算子的连续性，即将成为主角。



<!-- page 575: 书页 559, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 559 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 559 — §13.6 Functions（函数）：例 13.22–13.25 与全节小结</span>

## p559 <span style="color:#c0392b;">§13.6 函数（Functions）（续）</span>

本节标题"函数"在上一页（书页 558）已经开启，其引言指出：对 $f : \mathbb{R} \to \mathbb{R}$ 的极限与连续性的研究，可以通过研究把某个 metric space（度量空间）映到另一个 metric space（度量空间）的函数来加以推广；我们先看一些从一个 metric space（度量空间）到另一个 metric space（度量空间）的函数例子。上一页已给出例 13.21，本页继续给出例 13.22 至 13.25。

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.559</span>
**例 13.22**：我们可以把积分（integration）这一运算解释为一个 function（函数），它把 metric space（度量空间） $C[a, b]$ 映射到 $\mathbb{R}$，其定义为
```math
T(f) = \int_a^b f(t)\,dt
```
于是，积分可以被看成一个定义在由函数组成的 metric space（度量空间）之上的 real-valued function（实值函数）。$\square$

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.559</span>
**例 13.23**：我们定义一个函数 $S$，它把 metric space（度量空间） $C[a, b]$ 映射到自身，其定义为
```math
(S(f))(t) = \int_a^t f(s)\,ds
```
这样一来，indefinite integral（不定积分）的概念就被实现为 metric space（度量空间） $C[a, b]$ 上的一个 operation（运算）或函数，它的取值也在 $C[a, b]$ 之中。$\square$

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.559</span>
**例 13.24**：微分（differentiation）这一运算可以解释为某个恰当 metric space（度量空间）上的一个函数。设 $C^1[0, 1]$ 由在 $[0,1]$ 上具有 continuous derivatives（连续导数）的全体函数组成。我们定义函数 $D : C^1[0, 1] \to C[0, 1]$ 为
```math
D(f) = f'
```
若在这些空间上使用 sup metrics（上确界度量），那么我们就能把微分运算解释为一个从一个 metric space（度量空间）到另一个 metric space（度量空间）的函数。$\square$

<span style="color:#2471a3;font-weight:bold;">[example]</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.559</span>
**例 13.25**：若 $f$ 是区间 $[0, \pi]$ 上的连续函数，我们把它的 Fourier sine series（正弦级数）写作
```math
\sum_{k=1}^{\infty} b_k \sin kx
```
其中系数由 Fourier's formulas（傅里叶公式）给出：
```math
b_k = \frac{2}{\pi} \int_0^{\pi} f(t) \sin kt \, dt
```
稍稍转换一下视角，这个运算就可以放在 metric space（度量空间）的语境中来考虑。输入函数 $f$ 被变换成一个数列 $\{b_k\}$。因此，在“序列 $\{b_k\}$ 的各项由上述公式给出”这一理解之下，我们可以把它写作 $F(f) = \{b_k\}$。
那么，哪个 sequence space（序列空间）才恰当呢？Fourier 级数的 elementary inequalities（基本不等式）之一指明了该使用哪个空间。要证明下面这个不等式并不困难：
```math
\sum_{k=1}^{\infty} b_k^2 \le \frac{2}{\pi} \int_0^{\pi} f^2(t)\,dt
```
（这称为 Bessel's inequality（贝塞尔不等式）。）显然，我们可以把 $F$ 解释为从 $C[0, \pi]$ 到序列空间 $\ell_2$ 的一个映射。$\square$

> <span style="color:#7f8c8d">（译者核：此处常数 $\frac{2}{\pi}$ 正确——按本示例的傅里叶正弦系数约定 $b_k=\frac{2}{\pi}\int_0^{\pi} f(t)\sin kt\,dt$，函数 $\sqrt{\frac{2}{\pi}}\sin kt$ 在 $[0,\pi]$ 上构成标准正交系，故正余弦 Bessel 不等式为 $\sum_k b_k^2 \le \frac{2}{\pi}\int_0^{\pi} f^2$（Parseval 时取等号）。该 $\frac{2}{\pi}$ 与周期 $2\pi$ 的复傅里叶归一化（$\sum|c_k|^2\le\frac{1}{2\pi}\int_{-\pi}^{\pi}|f|^2$）不同，系由本节的 $b_k$ 归一化所致，非笔误。）</span>

在上述五个例子的每一个中，我们都引入了一个从一个 metric space（度量空间） $(X, d)$ 到另一个 metric space（度量空间） $(Y, e)$ 的函数 $f : X \to Y$。在例 13.22、13.23 与 13.24 中，我们遵循一个常见惯例：当这些 metric space（度量空间）同时也是 vector spaces（向量空间）时，就使用大写字母（$T$、$S$ 与 $D$）。我们常常使用变换（transformation）或 operator（算子）这两个术语来代替术语 function（函数）。

---

<!-- page 576: 书页 560, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 560 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 560 — §13.6 Metric Spaces（度量空间）、第 13 Chapter 13（章）页眉、13.6.1 Continuity（连续性）</span>

我们对 metric space（度量空间）之间函数的研究从 continuity（连续性）开始。随后我们继续研究 metric space（度量空间）之间两种特殊的连续函数，即 isometries（等距同构）与 homeomorphisms（同胚）。同胚（homeomorphism）是这样一类函数：它们不仅自身连续，而且其 inverses（逆函数）也连续。等距同构（isometry）则是保持距离的连续函数。

### p560 <span style="color:#c0392b;">13.6.1 连续性（Continuity）</span>

正如在从 $\mathbb{R}$ 到 $\mathbb{R}$ 的函数情形中那样，我们希望知道前面定义的这些函数（变换，transformations）的例子是否“连续”。在定义 metric space（度量空间）之间函数的连续性时，我们试图捕捉以下想法：
若 $T : X \to Y$，则称 $T$ 在 $x_0 \in X$ continuous（处连续），前提是 $x_0$ 附近的所有点都被映射到 $T(x_0)$ 附近的点。
我们以与处理从 $\mathbb{R}$ 的子集到 $\mathbb{R}$ 的函数（见 5.1.2 节）、以及从 $\mathbb{R}^n$ 的子集到 $\mathbb{R}^m$ 的函数（见 11.7 节）完全相同的方式，把上述想法精确化。

<span style="color:#2471a3;font-weight:bold;">[definition]</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.560</span>
**定义 13.26**：设 $(X, d)$ 与 $(Y, e)$ 为 metric space（度量空间），并设 $T : X \to Y$。若对每个收敛到 $x_0 \in X$ 的序列 $\{x_k\}$，序列 $\{T(x_k)\}$ 都收敛到 $T(x_0) \in Y$，则称 $T$ 在 $x_0 \in X$ 处连续。<span style="color:#7f8c8d">（核心定义句——序列刻画）</span>若 $T$ 在 $X$ 的每一点处都连续，则称 $T$ 是连续的。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 定义 13.26 把 metric space（度量空间）之间的连续性压缩成一句话：$x_k\to x_0$ 蕴含 $T(x_k)\to T(x_0)$。这是连续性的三种等价刻画——序列、$\varepsilon$-$\delta$、邻域——中最操作友好的一种，因为当前手上的脚手架（uniform convergence（一致收敛）、Bolzano–Weierstrass 性质）几乎全是序列语言。为什么在 metric space（度量空间）里序列刻画一定等价于 $\varepsilon$-$\delta$ 刻画？连续推序列只需把 $\delta$ 套在 $x_k\to x_0$ 上；反向用逆否：若 $T$ 在 $x_0$ 不连续，则存在 $\varepsilon>0$，对每个 $k$ 都存在 $x_k$ 满足 $d(x_k,x_0)<1/k$ 但 $e(T(x_k),T(x_0))\ge\varepsilon$，于是 $x_k\to x_0$ 而 $T(x_k)\not\to T(x_0)$。这个反向证明的关键是每个点都有可数的 open ball（开球）邻域基（第一可数性），所以序列已经够用。  用它证连续的标准套路是三步：任取 $X$ 中满足 $x_k\to x_0$ 的序列；利用 $d(x_k,x_0)\to0$ 和已知的映射性质推出 $e(T(x_k),T(x_0))\to0$；最后由序列的任意性下结论。当映射满足 Lipschitz 条件 $e(T(x),T(y))\le M\,d(x,y)$ 时，第二步一步完成：$e(T(x_k),T(x_0))\le M\,d(x_k,x_0)\to0$，这也是 13.6.1 各例最常用的估计。用它证不连续更省力：只需找到一条 $x_k\to x_0$ 的序列，使 $T(x_k)$ 不收敛到 $T(x_0)$；或者干脆找两条都趋于 $x_0$ 的序列，其像趋于不同极限。  这套证连续取任意序列、证不连续取一条序列的战术，正是全称与存在量词的直接翻译：连续性是全称断言，所有逼近序列都要保持收敛，而否定一个全称断言只需一个反例。你在实数轴上证极限与连续性时反复用过同一逻辑：任意 $\varepsilon$ 证存在，一个反例否证。第一性原理的洞察在于，连续性被改写为保序列收敛这一性质，拓扑问题被翻译成序列问题。不过要提醒一句，序列刻画在一般拓扑空间里会失效，那时需要把可数逼近推广为网（net，指标集不必是自然数，而允许带方向的偏序集，让越来越靠近仍有意义）或滤子（filter，直接收集最终事件的集合族）。定理 13.27、13.28 随后会把这同一条连续性翻译成更几何的邻域语言与 open set（开集）语言。练手时拿例 13.29–13.32 逐例标出取序列、估界、下结论三段即可。

---


你可以自行验证：此前对实值函数成立的那些连续性的 alternate characterizations（替代刻画），即 $\varepsilon$-$\delta$ 刻画（$\varepsilon$-$\delta$ characterization）与 neighborhood characterization（邻域刻画），在此处也成立。其证明是相同的。我们把这些刻画列出供参考。

<span style="color:#2471a3;font-weight:bold;">[theorem]</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.560</span>
**定理 13.27**：设 $(X, d)$ 与 $(Y, e)$ 为 metric space（度量空间），并设 $T : X \to Y$。
(i) $T$ 在 $x_0$ 处连续，当且仅当对 $T(x_0)$ 的每个邻域 $V$，都存在 $x_0$ 的一个邻域 $U$ 使得 $T(U) \subset V$。
(ii) $T$ 在 $x_0$ 处连续，当且仅当对每个 $\varepsilon > 0$ 都存在 $\delta > 0$，使得只要 $d(x, x_0) < \delta$ 就有 $e(T(x), T(x_0)) < \varepsilon$。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 定理 13.27 给出连续性的两张同一观点的照片。$\varepsilon$-$\delta$ 版你早在实数轴上学过：对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $d(x,x_0)<\delta$ 蕴含 $e(T(x),T(x_0))<\varepsilon$。邻域版则说：$T(x_0)$ 的每个邻域 $V$，其原像 $T^{-1}(V)$ 都包含某个含 $x_0$ 的邻域 $U$，等价地 $T(U)\subset V$。所谓邻域（neighborhood），在 metric space（度量空间）里就是包含一个以该点为中心的 open ball（开球）的集合；把 $\varepsilon$-$\delta$ 版里的 open ball（开球） $B(x_0,\delta)$、$B(T(x_0),\varepsilon)$ 换成任意的 $U$、$V$，就是邻域版。关键的新增是邻域版——它剥掉半径这个数值外壳，只保留邻域这一集合概念，已经是一次去数值化，为的是干净地过渡到定理 13.28 的 open set（开集）版。  两版为什么等价，看证明只用了一步翻译。由 $\varepsilon$-$\delta$ 推邻域：给定 $T(x_0)$ 的邻域 $V$，按定义 $V$ 含某个 open ball（开球） $B(T(x_0),\varepsilon)$；对该 $\varepsilon$ 取 $\delta$，令 $U=B(x_0,\delta)$，则 $U$ 是 $x_0$ 的邻域且 $T(U)\subset B(T(x_0),\varepsilon)\subset V$。反向更简单：给定 $\varepsilon$，把 $V$ 取成 open ball（开球） $B(T(x_0),\varepsilon)$，它当然是 $T(x_0)$ 的邻域；邻域版给出的 $U$ 含某个 open ball（开球） $B(x_0,\delta)$，于是 $d(x,x_0)<\delta$ 推出 $T(x)\in V$，即 $e(T(x),T(x_0))<\varepsilon$。所以两种语言的翻译完全由 open ball（开球）与邻域的关系完成，没有借用 $\mathbb{R}$ 的 completeness（完备性）、序或代数结构。  第一性原理的洞察：连续性的本质不是误差小于 $\varepsilon$ 这类数值陈述，而是一个挑战—回应博弈——你指定 $Y$ 中要多近（邻域 $V$），我都能在 $X$ 中给出足够近的范围（邻域 $U$）。$\varepsilon$ 与 $\delta$ 是这个博弈的计分，邻域与 open set（开集）是它的规则语言。这套任意—存在博弈贯穿整个分析：极限是一点的博弈，连续是逐点的博弈， uniform continuity（一致连续）与 uniform convergence（一致收敛）是同一个 $\delta$ 对全体点成立的博弈（第 9 章的 $\delta$ 不依赖点），而紧集上的连续自动 uniform continuity（一致连续）说明 compactness（紧致性）能把每点的局部赢法统一成全局赢法。CSAPP 的类比很贴切：把 $T$ 想成一条电路，$V$ 是输出允许的误差带，$U$ 是输入需要保证的精度带——连续性断言对任意输出误差要求，总存在充分的输入精度去满足它，这就是 robustness（鲁棒性）的形式定义。练手时把定理 13.27 的两个方向各写一遍，再证两个连续映射的复合仍连续：取复合后像点的邻域，用 $g$ 的连续性拉回一层，再用 $f$ 的连续性拉回一层即可。

---


一个重要的特殊情形如下。对于处处连续性（continuity everywhere）而言，最具意义的是处理 open sets（开集）的方式。请注意：当 $G \subset X$ 为 open set（开集）时，并不要求 image set（像集）$T(G)$ 为 open set（开集）；而是在当 $G \subset Y$ 为 open set（开集）时，要求 preimage（原像）$T^{-1}(G)$ 为 open set（开集）。

<span style="color:#2471a3;font-weight:bold;">[theorem]</span>
> <span style="color:#7f8c8d;">TBB §13.6, p.560</span>
**定理 13.28**：设 $(X, d)$ 与 $(Y, e)$ 为 metric space（度量空间），并设 $T : X \to Y$。则 $T$ 在 $X$ 的每一点处连续，当且仅当对 $Y$ 中的每个 open set（开集） $G$，集合
```math
T^{-1}(G) = \{x : T(x) \in G\}
```
在 $X$ 中都是 open set（开集）。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 定理 13.28 是全节最深刻的一条：$T$ 处处连续，当且仅当 $Y$ 中每个 open set（开集） $G$ 的原像 $T^{-1}(G)$ 在 $X$ 中都是 open set（开集）。译文特别提醒不要搞反：是原像承开性，像集不必保持开性（$T(G)$ 未必开）。一个最小反例：连续函数 $T(x)=x^2$ 把开区间 $(-1,1)$ 映成 $[0,1)$，右端取不到，不是 open set（开集）；常数映射更极端，把任何非空 open set（开集）映成 singleton set（单点集），而 singleton set（单点集）在通常度量下不是 open set（开集）。这个方向性不对称是理解定理的关键。为什么是原像而不是像？因为连续性本质上是局部、逐点的条件：$T$ 在 $x_0$ 连续只关心 $x_0$ 附近发生什么，而 $x_0$ 附近的点被 $T$ 送进 $G$ 翻译成集合语言正是 $x_0$ 是 $T^{-1}(G)$ 的 interior points（内点）。要求每个 open set（开集）的原像开，就等价于在每个点都做到这一点。反过来，若要求 open set（开集）的像仍开，那是 open mapping（开映射），是一个整体得多、强得多的条件，它管的是 $Y$ 那边的全局形状，不能由逐点连续推出。  证明方向一（连续推原像开）只要顺着定义走：任取 $x_0\in T^{-1}(G)$，则 $T(x_0)\in G$；$G$ 开给出 $\varepsilon$ 使 $B(T(x_0),\varepsilon)\subset G$；连续性给出 $\delta$ 使 $T(B(x_0,\delta))\subset B(T(x_0),\varepsilon)\subset G$，即 $B(x_0,\delta)\subset T^{-1}(G)$，所以 $x_0$ 是 interior points（内点）。方向二（原像开推连续）更便宜：给定 $x_0$ 与 $\varepsilon$，$B(T(x_0),\varepsilon)$ 是 $Y$ 中 open set（开集），其原像按假设是 $X$ 中 open set（开集）且含 $x_0$，于是含某个 $B(x_0,\delta)$，即 $d(x,x_0)<\delta$ 蕴含 $e(T(x),T(x_0))<\varepsilon$。两个方向都没有用到任何数轴结构。  直觉上可以把 $T$ 看成 pullback（拉回）：它把 $Y$ 的 open set（开集）族搬回 $X$，要求搬回来的仍是 $X$ 的 open set（开集）。由此连续性第一次被纯集合语言刻画，完全脱离距离数值——这直接为 homeomorphism（同胚）与 topological property（拓扑性质）铺路：既然连续性只依赖 open set（开集）族，那么凡是用 open set（开集）加原像能表达的映射性质，就只依赖拓扑结构而非具体度量；事实上一般拓扑空间正是把这条定理当定义用。对照 CSAPP 的接口思想：把 $X$ 与 $Y$ 想成两个模块，$Y$ 声明它认可的合法状态集合（open set（开集）），$T$ 的契约要求每个这样的集合经 $T^{-1}$ 拉回后仍是 $X$ 认可的合法状态集合；连续就是契约保持的精确版本。请把定义 13.26、定理 13.27、定理 13.28 三张照片并排：同一条连续性，分别用序列、邻域、 open set（开集）三种语言说话，这是一个概念多重刻画的典型样本。



## p560 §13.6 函数（Functions）（续）

<!-- page 577: 书页 561, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 561 ｜ §13.6 Functions（函数）</span>

你可以（在你熟悉的背景中用图画来）示意这些刻画，例如取 $\mathbb{R}^2$ 中的 $X=Y=\mathbb{R}^2$。

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">示例 13.29</span>：让我们再看一次示例 13.21。这里
```math
f(x_1,x_2)=\frac{x_1 x_2}{x_1^2+x_2^2}, \qquad f(0,0)=0.
```
让我们在 $(0,0)$ 处检查连续性。由于（按定义）$f(0,0)=0$，当且仅当对每一序列 $(u_n,v_n)\to(0,0)$ 都有 $\lim_{n\to\infty} f(u_n,v_n)=0$ 时，$f$ 在 $(0,0)$ 才连续。

只要有某一个序列使上述极限失败，就足以说明 $f$ 在那里不连续。例如，观察 $f(1/n,1/n)\to 1/2$。

[也许我们应当把 $f(0,0)$ 重新定义为 $1/2$；在这种情况下 $f$ 依然不连续，因为 $f(1/n,0)\to 0$。于是无论 $f(0,0)$ 取何值，都无法使该函数在那里连续。]

在其余每一点处都容易验证 $f$ 连续。取任一趋于 $(a,b)\neq(0,0)$ 的序列 $(u_n,v_n)$，并用通常的初等序列方法验证 $f(u_n,v_n)\to f(a,b)$。$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.561</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这是方向性序列证不连续的教科书级实例：$f(x_1,x_2)=\frac{x_1x_2}{x_1^2+x_2^2}$ 在原点无论赋何值都无法连续。用极坐标看得最清楚：令 $x_1=r\cos\theta$、$x_2=r\sin\theta$，则 $f=r^2\sin\theta\cos\theta/r^2=\sin\theta\cos\theta=\tfrac12\sin2\theta$，函数值与半径 $r$ 无关，只与靠近原点的方向角 $\theta$ 有关。于是沿对角线取序列 $(1/n,1/n)\to(0,0)$，函数值恒为 $1/2$；沿 $x_1=0$ 轴取 $(0,1/n)\to(0,0)$，函数值恒为 $0$。两条序列都趋于原点，函数值却趋于不同极限，因此二重极限不存在，原点赋任何值也救不回来。  第一性原理的洞察：极限沿不同方向可以取不同值，而连续性要求所有走近方式收敛到同一个值。一元函数只有左右两侧可走，多元函数却有无数条直线、更有抛物线等曲线路径，所以逐方向检查的工作量完全不同。沿直线 $x_2=m x_1$ 逼近时，$f=m/(1+m^2)$，不同斜率给出不同极限：$m=0$ 得 $0$，$m=1$ 得 $1/2$，$m=2$ 得 $2/5$。更微妙的是，即使沿每一条直线路径都收敛到同一个值，仍不足以保证二重极限存在——例如 $g(x,y)=\frac{xy^2}{x^2+y^4}$ 沿所有直线 $y=mx$ 都趋于 $0$，但沿抛物线 $x=y^2$ 趋于 $1/2$。这也解释了为什么序列刻画（定义 13.26）在此最省力：$\varepsilon$-$\delta$ 要一次性给出一条对所有路径同时有效的 $\delta$，而序列刻画只需逐条击破路径。本书译文还指出，即使把 $f(0,0)$ 重设为 $1/2$，沿 $x_1=0$ 轴仍得到极限 $0$——所以露馅的不是原点赋值，而是方向极限不一致。CSAPP 里有个同构的现象：浮点加法不满足结合律，$(a+b)+c$ 与 $a+(b+c)$ 可能不同，计算路径不同结果可能不同。请以本例为模板理解：$\lim_{x\to a}$ 存在必须与路径选择无关。

---

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">示例 13.30</span>：让我们再看一次示例 13.22。这里
```math
T(f)=\int_a^b f(t)\,dt.
```
若在 $X$ 中 $f_k\to f$，则 $f_k\to f$ 在 $[a,b]$ 上 uniform convergence（一致收敛）。由定理 9.26，
```math
\int_a^b f_k(t)\,dt\ \to\ \int_a^b f(t)\,dt,
```
也就是说在 $\mathbb{R}$ 中 $T(f_k)\to T(f)$。于是 $T$ 在 $f$ 处连续。由于这对所有 $f\in C[a,b]$ 都成立，$T$ 在整个 $C[a,b]$ 上连续。$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.561</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">示例 13.31</span>：让我们再看一次示例 13.23。我们验证由
```math
(S(f))(t)=\int_a^t f(s)\,ds
```
定义的 $S$ 在每一 $f\in C[a,b]$ 处连续。设在该 metric space（度量空间）中 $f_k\to f$。这意味着当 $k\to\infty$ 时
```math
d(f_k,f)=\max_t |f_k(t)-f(t)|\to 0
```
（也就是说 $f_k\to f$ 在 $[a,b]$ 上一致收敛）。你应当验证以下计算中的每一步：
```math
d(S(f_k),S(f))=\max_t |(S(f_k))(t)-(S(f))(t)|
```
```math
=\max_t \left|\int_a^t (f_k(s)-f(s))\,ds\right|
```
```math
\le \max_t \int_a^t |f_k(s)-f(s)|\,ds =\int_a^b |f_k(s)-f(s)|\,ds
```
```math
\le (b-a)\max_t |f_k(t)-f(t)| = (b-a)d(f_k,f).
```

<!-- page 578: 书页 562, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 562 ｜ §13.6 Functions（函数）</span>

由假设 $\lim_{k\to\infty} d(f_k,f)=0$，我们可得出 $\lim_{k\to\infty} d(S(f_k),S(f))=0$。因此 $S(f_k)\to S(f)$，从而 $S$ 连续。$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.561</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.30、13.31 是用 uniform convergence（一致收敛）加定理 9.26 证算子连续、并由此引出 Lipschitz/ operator norm（算子范数）估计模板的第一个案例。以例 13.31 的变上限积分算子 $S$ 为例，核心是一步直框：对任意 $t\in[a,b]$，$|S(f_k)(t)-S(f)(t)|=\left|\int_a^t(f_k-f)\right|\le\int_a^t|f_k-f|\le(t-a)\,d(f_k,f)\le(b-a)\,d(f_k,f)$，两边对 $t$ 取上确界即得 $d(S(f_k),S(f))\le(b-a)\,d(f_k,f)$。于是 $d(f_k,f)\to0$ 必然推出 $d(S(f_k),S(f))\to0$，连续性随之而来。例 13.30 的定积分 $T(f)=\int_a^b f$ 同样线性，且 $|T(f_k)-T(f)|\le(b-a)\,d(f_k,f)$，证明更短。  放大因子 $(b-a)$ 是 operator norm（有界线性 operator norm（算子范数））的最早雏形。注意这句话的适用范围：在赋范线性空间（normed linear space）之间，线性算子连续当且仅当存在常数 $M$ 使 $d(Tf,Tg)\le M\,d(f,g)$，即 Lipschitz 条件；没有线性结构的一般 metric space（度量空间）谈不上 operator norm（算子范数）。证明这个等价只需两步：若 $T$ 在 $0$ 点连续，则存在 $\delta$ 使 $\|x\|<\delta$ 时 $\|Tx\|<1$；对任意 $x\ne0$，缩放 $\delta x/(2\|x\|)$ 后代入得 $\|Tx\|<2\|x\|/\delta$，取 $M=2/\delta$ 即得界；反过来有界显然蕴含 Lipschitz 连续。第一性原理的直觉要说得准确：积分把误差按区间长度累积，最坏情形是把常数误差放大 $(b-a)$ 倍——当 $b-a>1$ 时确实放大，关键是有界放大而非无界；说积分一定压缩误差是不对的。事实上取 $f\equiv1$，$T(f)=b-a$ 而 $d(f,0)=1$，放大倍数恰好达到 $b-a$，说明这个上界是紧的。与之相对，例 13.32 的微分是取斜率，对高频小振幅抖动可以无界放大。对照 Strang 线性代数：线性映射连续等价于 norm（范数）有界，正如矩阵满足 $\|Ax\|\le\|A\|\|x\|$，$S$ 正是无穷维版本的矩阵，$(b-a)$ 是它的一个 norm（范数）上界。数值分析的视角：$d(S(f_k),S(f))\le(b-a)\,d(f_k,f)$ 是一条误差传递上界——输入误差经算子后至多按常数倍增长，这正是 condition number（条件数）思想的雏形，与 CSAPP 中算法稳定、误差不爆炸的关切同源。你在第 9 章已建立 uniform convergence（一致收敛）可穿过积分号（定理 9.26），这里不过是用度量语言把同一事实重述为 $S$ 连续。

---

> <span style="color:#7f8c8d">书页 562 — 示例 13.32、关于算子的注记、习题区</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">示例 13.32</span>：让我们再看一次示例 13.24。我们问由 $D(f)=f'$ 定义的函数 $D:C^1[0,1]\to C[0,1]$ 是否连续。我们必须回忆所用到的度量。我们在两个空间 $C^1[0,1]$ 与 $C[0,1]$ 上都使用 sup metric（上确界度量）。于是 $f_k\to f$ 当且仅当 $f_k\to f$ 在 $[0,1]$ 上 uniform convergence（一致收敛）。一个具体的例子就足以表明 $D$ 不连续。对每个 $k\in\mathbb{N}$，令 $f_k(t)=t^k/k$。则 $C^1[0,1]$ 中 $f_k\to 0$。为使 $D$ 连续，必须有 $C[0,1]$ 中 $D(f_k)\to D(0)=0$。但
```math
D(f_k)(t)=f_k'(t)=t^{k-1},
```
而这一序列在 $C[0,1]$ 中不收敛。（若我们在 $C^1[0,1]$ 上改用一个不同的度量，答案可能大不相同。）$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.562</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 例 13.32 用一条序列 $f_k(t)=t^k/k$ 就击倒了微分算子 $D$，是反例序列证不连续（Lipschitz 失效）的标准模板。在 $C^1[0,1]$ 的 sup metric（上确界度量）下，$d(f_k,0)=\sup_{t\in[0,1]}|t^k/k|=1/k\to0$，所以 $f_k\to0$；但 $D(f_k)=t^{k-1}$ 的像序列满足 $d(D(f_k),0)=\sup_{t\in[0,1]}t^{k-1}=1$，对一切 $k$ 都不趋于 $0$。于是序列收敛被 $D$ 破坏，按定义 13.26 它在 sup metric（上确界度量）下不连续。若嫌 $t^k/k$ 还不够直白，可以换 $f_k(t)=\sin(kt)/k$：函数值被 $1/k$ 压向零，导数却是 $\cos(kt)$，上确界恒为 $1$，小函数带大导数的效果更触目。  第一性原理的洞察：微分把小振幅振荡放大成大斜率。$t^k/k$ 的函数值被因子 $1/k$ 压向零，但其斜率在 $t=1$ 处始终等于 $1$；这是高频小振幅函数经微分爆表的典型。上确界度量（sup metric）（uniform convergence（一致收敛））只约束函数值处处接近，约束不了导数接近；要让微分连续，必须换一个同时惩罚函数值与导数差的度量——$C^1$ norm（范数） $\|f\|_{C^1}=\max|f|+\max|f'|$ 正是为此设计，因为 $\|Df\|_{\sup}\le\|f\|_{C^1}$，$D$ 从 $(C^1,\|\cdot\|_{C^1})$ 到 $(C,\sup)$ 立刻有界、连续；再往前走就是 Sobolev 空间（Sobolev space，把函数与若干阶导数的积分同时纳入范数）的思路。对照 CSAPP 与信号处理：微分是高通滤波器，放大噪声的高频分量，所以数值微分对数据噪声远比数值积分敏感；差分格式 $(f(x+h)-f(x))/h$ 会把大小为 $\eta$ 的噪声放大成约 $\eta/h$ 的输出噪声，步长 $h$ 越小越糟，这就是数值微分不能一味加密网格的原因。数值分析语言里这等价于微分算子无界、 condition number（条件数）无穷：任意小的输入误差都可能被放大为可观的输出误差。本书译文末尾提醒，若在 $C^1[0,1]$ 上换一个度量，答案可能大不相同——连续性依赖所选度量，这正是 §13.5 两度量比较的生动注脚。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（注）：</span>：注意，示例 13.22 与 13.23 涉及由积分定义的算子。这类算子通常（但并非总是）连续。示例 13.24 展示的是一个微分算子；对这种算子而言，连续性往往失效。（但请参见本节末尾的习题 13.6.16。）

> <span style="color:#7f8c8d">*（本页其余部分为 §13.6 习题区 Exercises 13.6.1–13.6.7，按约定跳过。）*</span>



## p562 §13.6 续：同胚 Homeomorphisms

<!-- page 579: 书页 563, §13.6 Functions（函数）, Problems -->
> <span style="color:#7f8c8d;"> p 563 ｜ §13.6 Functions（函数）, Problems</span>

> <span style="color:#7f8c8d">书页 563 …</span>


> <span style="color:#7f8c8d">*（本页为 §13.6 习题区，含习题 13.6.8–13.6.19，按约定跳过。）*</span>

<!-- page 580: 书页 564, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 564 ｜ §13.6 Functions（函数）</span>

### p564 同胚（Homeomorphisms）

度量空间（metric space）之间的**homeomorphism**（同胚）是指一个 one-to-one onto（一一到上）的映射，它连续，且其逆映射也同样连续。

为引出对 homeomorphism（同胚）的讨论，让我们考虑前面若干习题中已经提示过的两个问题。首先，设一个集合 $X$ 配有两种不同的度量 $d_1$ 与 $d_2$。虽然 $(X,d_1)$ 与 $(X,d_2)$ 作为 metric space（度量空间）可能是不同的，但二者仍可能具有密切相关的性质。我们究竟何时能识别出它们拥有相同的 open set（开集）、相同的 closed set（闭集）、相同的 convergent sequence（收敛序列）等等呢？下面的例子在一个具体背景下讨论这个问题。

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.33**：考虑定义在平面 $\mathbb{R}^2$ 上的三种度量 $d_1$、$d_2$ 与 $d_\infty$：
```math
d_1(x,y) = |x_1 - y_1| + |x_2 - y_2|,
```
```math
d_2(x,y) = \sqrt{(x_1 - y_1)^2 + (x_2 - y_2)^2},
```
```math
d_\infty(x,y) = \max\{|x_1 - y_1|, |x_2 - y_2|\},
```

> <span style="color:#7f8c8d;">TBB §13.6, p.564</span>

> <span style="color:#7f8c8d">*（例 13.33 关于三种度量等价性的讨论在下一页继续。）*</span>



## p564 第 13 章 度量空间（Metric Spaces）· §13.6

<!-- page 581: 书页 565, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 565 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 565 …（承接 §13.6 对函数与三种度量关系的讨论）</span>

对于点 $x = (x_1, x_2)$、$y = (y_1, y_2)$，我们已在**示例 13.4** 与**习题 13.2.6** 中见过这 metric（三种度量）。

虽然它们是在 $\mathbb{R}^2$ 上三种不同的度量，但我们将会看到，在三种度量下的 open set（开集）是相同的，convergent sequence（收敛序列）也是完全一致的。为什么会出现这种情况？

考察以原点为中心的若干个单位球，可以帮助解释其中的缘由。（我们这里的分析会重复部分 §11.6.2 的论述，你此前可能跳过了那里。）第 456 页的**图 11.4** 展示了这三种度量下以原点为中心的三个单位球。更一般地，关于度量 $d_\infty$、以 $x$ 为中心、半径为 $r$ 的 open ball（开球），其内部是一个各边平行于坐标轴的正方形；它的中心在 $x$，边长等于 $2r$。对于度量 $d_2$，该球是以半径 $r$ 的圆的内侧；而对于 $d_1$，该球是边长为 $r\sqrt{2}$、各边平行于直线 $x_2 = \pm x_1$ 的正方形之内侧。

让我们把这三个空间 $(\mathbb{R}^2, d_1)$、$(\mathbb{R}^2, d_2)$ 与 $(\mathbb{R}^2, d_\infty)$ 中的球分别记为 $B_1(x, r)$、$B_2(x, r)$ 与 $B_\infty(x, r)$。用解析方法容易验证，对每个 $x \in \mathbb{R}^2$ 与 $r > 0$，恒有

```math
B_1(x, r) \subset B_2(x, r) \subset B_\infty(x, r). \tag{5}
```

此外，对每个 $x \in \mathbb{R}^2$ 与 $r > 0$，都存在 $s > 0$ 使得

```math
B_\infty(x, s) \subset B_1(x, r). \tag{6}
```

（见**习题 13.6.24**。）由此可知：关于某一种度量、以 $x$ 为中心的任一球，都包含关于另外两种度量中任意一种、以 $x$ 为中心的某个球。于是，关于其中一种度量是 open set（开集）的任一集合，关于另外两种度量也同样是 open set（开集）。 $\square$

我们这份例子所揭示的事实——三种不同的度量竟然给出同一族 open set（开集）——具有重要的后果。如果 open set（开集）相同，那么 convergent sequence（收敛序列）就相同；如果 open set（开集）相同，那么连续函数就相同。因此，关于其中一种度量收敛到某点 $x_0$ 的任一序列 $\{x_n\}$，关于另外两种度量同样收敛到 $x_0$。进一步地，一个把 $\mathbb{R}^2$ 映入 metric space（度量空间） $(Y, e)$ 的函数 $f$，关于其中一种度量连续，当且仅当它关于另外两种度量也连续。

我们可以用一句话总结上面的例子：三个 metric space（度量空间） $(\mathbb{R}^2, d_1)$、$(\mathbb{R}^2, d_2)$ 与 $(\mathbb{R}^2, d_\infty)$ 具有相同的「 topological property（拓扑性质）」（topological property）；从拓扑（topology）的观点看，它们是难以区分的。我们需要把这一概念弄精确。我们例子中的关键观察在于相对三种度量各自的 open set（开集）。一个 metric space（度量空间）的拓扑，简单地说就是它的 open set（开集）族。因此，粗略地讲，所谓 topological property（拓扑性质），就是能够用 open set（开集）来表达、而不必直接用该空间上定义的度量来表达的性质。

在陈述我们的定义之前，先考虑第二个问题。假设两个 metric space（度量空间） $(X, d)$ 与 $(Y, e)$ 密切相关，其含义是存在一个一一的、映上的函数 $h : X \to Y$。于是 $Y = h(X)$ 就是 $X$ 的一个「副本」，且每个点 $x \in X$ 对应到唯一的点 $y = h(x) \in Y$。问题是这样：$h$ 还应具备哪些额外性质，才能使 $X$ 的 open set（开集）与 $Y$ 的 open set（开集）之间维持同样的关系——即 $G$ 是 $X$ 的开子集当且仅当 $h(G)$ 是 $Y$ 的开子集？这个问题的答案蕴含在如下定义之中。

<!-- page 582: 书页 566, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 566 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 566 …</span>

## p566 定义 13.34（同胚 / 拓扑等价）

<span style="color:#2471a3;font-weight:bold;">[definition]</span> <span style="color:#c0392b;font-weight:bold;">定义 13.34：</span> 设 $(X, d)$ 与 $(Y, e)$ 是 metric space（度量空间）。一个函数 $h : X \to Y$ 称为 homeomorphism（同胚），如果它满足以下条件：
若下列四条同时成立，则 $h$ 称为 homeomorphism（同胚）。

1. $h$ 是 one-to-one（一一）的，
2. $h$ 把 $X$ 映到 $Y$ onto（上），
3. $h$ 是 continuous（连续的），且
4. $h^{-1}$ 是连续的。

条件（4）等价于 $h$ 是一个 open map（开映射），即 $h$ 把 $X$ 中的 open set（开集）映到 $Y$ 中的 open set（开集）（**定理 13.28**）。若存在一个把其中一个空间映到另一个空间上的 homeomorphism（同胚），就称这两个 metric space 是 homeomorphic（同胚）的或 topologically equivalent（拓扑等价）。在 homeomorphism（同胚）作用下保持不变的性质称为 topological property（拓扑性质）。一些 topological property（拓扑性质）列在**习题 13.6.21** 中。下面给出一些 topologically equivalent（拓扑等价）的空间的例子。

## p566 例 13.35（开区间 $(-1,1)$ 与 $\mathbb{R}$ 同胚）


> <span style="color:#7f8c8d;">TBB §13.6, p.566</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.35（Example 13.35）：** 空间 $X = (-1, 1)$ 与 $Y = \mathbb{R}$，两者均配备通常度量，是 topologically equivalent（拓扑等价）的。［取适当的 homeomorphism（同胚）为 $h(x) = \tan(\pi x / 2)$。］ $\square$

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 三个例子合起来示范如何构造与识别同胚（homeomorphism：一一、连续、逆也连续的映射）。例 13.35 用 $h(x)=\tan(\pi x/2)$（原文若用其他严格递增双射，公式以原文为准）把有界开区间 $(-1,1)$ 映到无界的 $\mathbb{R}$：$h$ 严格递增、连续，反函数 $h^{-1}(y)=\frac{2}{\pi}\arctan y$ 也连续，因而是 homeomorphism（同胚）。它说明 boundedness（有界性）对 homeomorphism（同胚）毫无意义—— homeomorphism（同胚）只保拓扑（open set（开集））结构，不保距离与 boundedness（有界性），所以「有界/无界」不是 topological property（拓扑性质）， diameter（直径）也不是。例 13.36 取欧氏平面上的双曲线右支 $H=\{(x_1,x_2):x_1>0,\ x_2=1/x_1\}$，用投影 $h(x_1,x_2)=x_1$ 把它映到 $(0,\infty)$，逆为 $t\mapsto(t,1/t)$，双向连续。若直觉仍把 $\mathbb{R}^2$ 里的双曲线想成弯曲的曲线、把 $(0,\infty)$ 想成直线段， homeomorphism（同胚）却说它们拓扑相同：连续变形允许拉伸、压缩，只是不许撕裂、粘合。这正是 topology（橡皮几何）的原始图像， homeomorphism（同胚）就是双向连续变形。例 13.37 用 identity map（恒等映射） $\mathrm{id}$ 证明三种度量诱导同一拓扑：只要 $B_\infty(x,s)\subset B_1(x,r)$ 之类的套球不等式给出各度量下的 open set（开集）完全相同，$\mathrm{id}$ 就自动双向连续。第一性原理：证 homeomorphism（同胚）的高效路径是「先有一一对应，再验证双向保 open set（开集）」，而 $\mathrm{id}$ 与套球关系把构造新映射的工作省掉了。顺带提醒：连续双射未必 homeomorphism（同胚），逆连续必须单独验证；例 13.35–13.37 里逆都具体写出或由套球保证。同胚（homeomorphism）还是 equivalence relation（等价关系）（反身、对称、传递），把空间分成 topologically equivalent（拓扑等价）类，同一类里的「橡皮形状」都相同。类比 CSAPP：同胚（homeomorphism）像换个实现不改接口；反观闭区间 $[c,d]$ 与开区间 $(a,b)$，前者紧致（Heine–Borel）而后者不紧致，连续映射保持 compactness（紧致性），故两者不可能 homeomorphism（同胚）—— boundary（边界）/紧致这类 topological property（拓扑性质）不可通约，正好预告下一节的拓扑不变量。

---

## p566 例 13.36 / 13.37（双曲线 ↔ $(0,\infty)$，三度量恒等映射）

> <span style="color:#7f8c8d;">TBB §13.6, p.566</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.36（Example 13.36）：** 空间
$X = \{(x_1, x_2) \in \mathbb{R}^2 : x_2 = 1/x_1,\; x_1 > 0\}$
配备欧几里得度量（euclidean metric），与区间 $Y = (0, \infty)$ 是 topologically equivalent（拓扑等价）的。［取 homeomorphism（同胚）为 $h(x_1, x_2) = x_1$。］ $\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.566</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.37（Example 13.37）：** 例 13.33 中的三个空间 $(\mathbb{R}^2, d_1)$、$(\mathbb{R}^2, d_2)$ 与 $(\mathbb{R}^2, d_\infty)$ 是 topologically equivalent（拓扑等价）的。对任意一对空间，取 $h$ 为 identity map（恒等映射）。可以用断言式（5）与（6）来证明 $h$ 是一个 homeomorphism（同胚）。由于 identity map（恒等映射）是 homeomorphism（同胚），我们可以说得更多：对三种度量中的每一种， open set（开集）都是相同的。 $\square$

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这是证明两个度量诱导同一拓扑的通用模板，例 13.33 是标准示范。对 $\mathbb{R}^2$ 上的三种度量 $d_1(x,y)=|x_1-y_1|+|x_2-y_2|$、$d_2=\sqrt{(x_1-y_1)^2+(x_2-y_2)^2}$、$d_\infty=\max(|x_1-y_1|,|x_2-y_2|)$，先有不等式 $d_\infty\le d_2\le d_1$，故 open ball（开球）满足 $B_1(x,r)\subset B_2(x,r)\subset B_\infty(x,r)$；反向有 $|a|+|b|\le 2\max(|a|,|b|)$ 即 $d_1\le 2d_\infty$，取 $s=r/2$ 得 $B_\infty(x,s)\subset B_1(x,r)$。于是任意度量下的每个 open ball（开球）都含另一个度量下同心的某个 open ball（开球）；而 open set（开集）的定义是「每点都被一个 open ball（开球）包住」，所以三种度量选出完全相同的 open set（开集）族。这套「球套球」夹逼法不必枚举 open set（开集），只要每个 open ball（开球）能在对方体系里被套住，拓扑就相同。第一性原理：三种球的形状（$d_1$ 菱形、$d_2$ 圆盘、$d_\infty$ 正方形）差异很大，但拓扑只关心包含关系与「落入邻域」，不关心邻域是圆是方，因为收敛只要求最终进入任意给定的邻域。对照 Strang：$d_1,d_2,d_\infty$ 分别是 $\ell_1,\ell_2,\ell_\infty$ norm（范数）诱导的度量；有限维 norm（范数）两两等价，如 $\|x\|_\infty\le\|x\|_2\le\|x\|_1\le\sqrt n\|x\|_2\le n\|x\|_\infty$，系数只依赖维数 $n$——这正是 Strang norm（范数）估计的直接应用，也是 $\mathbb{R}^n$ 中任意 norm（范数）等价的雏形。CSAPP 抽象层隐喻再次生效：三种度量是三种底层实现， open set（开集）族是公开接口，接口一致则上层收敛、连续行为无差别。注意「度量等价」是 topologically equivalent（拓扑等价）（诱导同一 open set（开集）族），不是等距：三种度量给出的距离数值并不相同，只是判定 open set（开集）的结果一致；等距是更强的刚性结论（见 §13.6.3）。

---

> <span style="color:#7f8c8d;">TBB §13.6, p.566</span>

<span style="color:#1e8449;font-weight:bold;">[note] Note（注）：</span> 在最后一个例子中，三种度量给出了 $\mathbb{R}^2$ 完全相同的 open set（开集）族。然而，并不总成立：如果 $d$ 与 $e$ 是集合 $X$ 上的两个度量，且 $(X, d)$ homeomorphism（同胚）于 $(X, e)$，那么 $d$ 与 $e$ 未必诱导出同一族 open set（开集）。（见 Exercise 13.6.30。）事实上成立的是：若 $h : (X, d) \to (X, e)$ 是一个 homeomorphism（同胚），那么集合 $A \subset X$ 在 $(X, d)$ 中为 open set（开集），当且仅当集合 $h(A)$ 关于 $(X, e)$ 是 open set（开集）。

有时两个空间是否 homeomorphism（同胚）并不立刻一目了然。证明两空间不 homeomorphism（同胚）的一种方式，是找出某个 topological property（拓扑性质），这个性质为其中一个空间具有、而另一个空间却不具有。



## p566 §13.6 函数（Functions）（续）

<!-- page 583: 书页 567, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 567 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 567</span>

## p567 例 13.38 / 13.39（用拓扑不变量证不同胚）

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.38（Example 13.38）**：例如，$\mathbb{R}$ 中的开区间 $(a,b)$ 不能与闭区间 $[c,d]$（就通常度量而言） homeomorphism（同胚）。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这两例示范用拓扑不变量证明两个空间不 homeomorphism（同胚）的模板：要证 $X\not\cong Y$，找出一个在 homeomorphism（同胚）下保持不变的性质 $P$，使 $P(X)$ 成立而 $P(Y)$ 不成立。例 13.38 的武器是 Bolzano–Weierstrass 性质（在 metric space（度量空间）中等价于 compactness（紧致性））：$[c,d]$ 闭而有界，由第 11 章 Heine–Borel 定理知它紧致，故任一序列都有收敛子列且极限仍落在 $[c,d]$；而 $(a,b)$ 中可取 $x_n=b-\frac{b-a}{n+1}$ 单调逼近端点 $b$，该序列在 $(a,b)$ 内无极限，任何子列同样逃向端点，故没有收敛子列。若存在 homeomorphism（同胚） $f:[c,d]\to(a,b)$，把 $(a,b)$ 中无收敛子列的序列 $y_n$ 用 $f^{-1}$ 拉回， compactness（紧致性）给出收敛子列，$f$ 连续再把它映成 $y_n$ 的收敛子列，矛盾。把 compactness（紧致性）说成「任一 open cover（开覆盖）有 finite subcover（有限子覆盖）」时，连续性会把目标空间的 open cover（开覆盖）拉回为定义域的 open cover（开覆盖）， compactness（紧致性）随之搬运过去——这是「连续像保持紧致」的机制。例 13.39 的武器是基数（势）：同胚（homeomorphism）是一一映射，必然保持集合的势；$\mathbb{Q}$ 可数而 $\mathbb{R}\setminus\mathbb{Q}$ 不可数（6.042J 里你用 Cantor 对角线法证过 $\mathbb{R}$ 不可数），两者不可能一一对应，更不可能 homeomorphism（同胚）。第一性原理：证存在映射靠构造，证不存在映射只能靠「若存在则破坏不变量」的反证法——这与 6.042J 证 $\mathbb{N}$ 与 $\mathbb{R}$ 不等势的策略如出一辙。沉淀一个区分：紧致性（Bolzano–Weierstrass 性质）、子集的稠密性、可数性都是 topological property（拓扑性质）（homeomorphism（同胚）不变）；而 boundedness（有界性）、 diameter（直径）、 norm（范数）大小不是（例 13.35 已示范）。CSAPP 类比：内存大小、时钟频率等资源上限像非 topological property（拓扑性质），可随意换实现；而停机问题这类不可判定的底层障碍则像 topological property（拓扑性质），任你怎么重组计算都绕不开。

这里不被保持的性质是 Bolzano-Weierstrass property（波尔查诺—魏尔斯特拉斯性质）：$[c,d]$ 中任一序列都必含收敛 subsequence（子序列），而这一性质对 $(a,b)$ 并不成立。

> <span style="color:#7f8c8d;">TBB §13.6, p.567</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.39（Example 13.39）**：$\mathbb{Q}$ 不能与 $\mathbb{R} \setminus \mathbb{Q}$ homeomorphism（同胚）。

这里不被保持的性质是 countability（可数性）：同胚（homeomorphism）不可能把可数集映到不可数集。

> <span style="color:#7f8c8d;">TBB §13.6, p.567</span>

我们将在习题中给出更多 homeomorphism（同胚）空间的例子。

> <span style="color:#7f8c8d">*（书页 567 其余部分为 §13.6 习题区，含习题 13.6.20–13.6.25，按约定跳过。）*</span>

<!-- page 584: 书页 568, §13.6 Functions（函数）, Problems -->
> <span style="color:#7f8c8d;"> p 568 ｜ §13.6 Functions（函数）, Problems</span>

> <span style="color:#7f8c8d">书页 568</span>

> <span style="color:#7f8c8d">*（书页 568 全部为 §13.6 习题区，含习题 13.6.26–13.6.34，按约定跳过。）*</span>



<!-- page 585: 书页 569, §13.6 Functions（函数）, Problems -->
> <span style="color:#7f8c8d;"> p 569 ｜ §13.6 Functions（函数）, Problems</span>

> <span style="color:#7f8c8d">书页 569 …</span>

> <span style="color:#7f8c8d">*（本页为 §13.6 习题区，含习题 13.6.34–13.6.43，按约定整页跳过。）*</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> isometry（等距同构）比 homeomorphism（同胚）细：它直接保持距离 $e(h(x),h(y))=d(x,y)$。由保距立刻得到单射（不同点距离非零）与 Lipschitz 连续，且逆在像上同样保距；当 $h$ 满射时，它是一一、连续、逆也连续的 homeomorphism（同胚）。于是有层次链：满射 isometry（等距同构） ⊂ homeomorphism（同胚） ⊂ 连续双射，越粗的层次保持的性质越少；注意两个反方向都不成立——连续双射的逆未必连续（一般空间）， homeomorphism（同胚）也不必保距离（例 13.35 的 $\tan$ 把有限长度拉成无限）。对照 Strang：$\mathbb{R}^n$ 中保 norm（范数）的线性映射恰为正交变换（$Q^TQ=I$，$\|Qx\|=\|x\|$），即旋转与反射；再允许平移，才得到欧氏空间的全部刚体运动——平移不是线性映射而是仿射等距，这一点常被忽略。所以 isometry（等距同构）是「刚体」视角（长度、能量不变）， homeomorphism（同胚）是「橡皮」视角（只保拓扑），两者张力正是度量结构与拓扑结构的化身。例 13.41–13.45 的共性：在两个底层构造不同但距离结构相同的空间之间，找到保距离双射，就可在度量意义下把它们视为同一空间。泛函分析里这个观点极要紧：例如任何 separable（可分） metric space（度量空间）都能等距嵌入 $\ell_\infty$（选一个稠密点列，把每个点映为它到该点列各点的距离差序列），从而把连续函数空间翻译成序列空间研究；而 $\ell_2$ 上的 unitary operator（等距对应酉算子），Fourier 变换就是 $L^2$ 上的 isometry（等距同构），Plancherel 定理给出 $\|\hat f\|_2=\|f\|_2$。例 13.25 的 Bessel 不等式 $\sum b_k^2\le\frac{2}{\pi}\int f^2$（常数随正交归一化而变）正是「 norm（范数）不放大」的一半，Parseval 等号补齐另一半。所以 isometry（等距同构）不只表示空间「长得一样」，它保证换坐标系/变换域时长度与能量严格不变——这正是 Strang 里 Gram–Schmidt 正交化与酉矩阵精神在无穷维的延续。两个空间等距还意味着所有仅由距离定义的性质（diameter（直径）、 boundedness（有界性）、 completeness（完备性）、 totally bounded（全有界）性）同步转移，这些量因此成为否证等距的现成不变量。

---


<!-- page 586: 书页 570, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 570 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 570 …</span>

> <span style="color:#7f8c8d">*（本页前半部分仍为 §13.6 习题区尾声，含习题 13.6.43(b)(c)–13.6.45，按约定跳过。）*</span>


### p570 §13.6.3 等距同构 Isometries

当两个 metric space（度量空间） $(X, d)$ 与 $(Y, e)$ topologically equivalent（拓扑等价）时，它们会共享某些性质——若其中一个空间具备某种性质，则另一个空间亦然。

$X$ 中子集的 topological property（拓扑性质）会如实地 carry over（迁移）到 $Y$ 中它们对应的 image（像）之上。

拓扑性质（topological property）的具体例子已分别在习题 13.6.21 与 13.6.37 中给出。

我们将在 §13.7 与 §13.12 两节进一步研究两种重要的 topological property（拓扑性质）——separability（可分性）与 compactness（紧致性），它们是 metric space（度量空间）理论中的关键概念。

然而，两个 topologically equivalent（拓扑等价）的空间仍然可能具有截然不同的性质。

> <span style="color:#7f8c8d">*（例如，$(0,1)$ 与 $(0,\infty)$ 虽然拓扑等价，但其中一个有界、另一个无界。）*</span>

于是自然要问：究竟哪种更强的等价概念，才能精确刻画"两个空间具有完全一致的 metric space（度量空间）性质"这一情形？

这种更强的 metric space（度量空间）等价形式，正是建立在 isometry（等距同构）或 congruence（全等）的概念之上。

回忆初等几何中所学：例如，若平面内三角形 $T_1$ 的三条边分别与三角形 $T_2$ 的三条边长度相等，则 $T_1$ 与 $T_2$ 是 congruent（全等的）。

这表明 $T_1$ 可以通过刚体运动（rigid motion，刚性移动）被整体移动到与三角形 $T_2$ 完全重合。

我们完全可以在 metric space（度量空间）的普遍框架下，把这个"刚体运动"的概念精确化到严格的数学形式。

<span style="color:#2471a3;font-weight:bold;">[definition]</span>

<span style="color:#c0392b;font-weight:bold;">定义 13.40（isometry（等距同构） isometry）</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 这里实际在建立 equivalence relation（等价关系）的阶梯。同胚（homeomorphism）是 topologically equivalent（拓扑等价）（保 open set（开集）、保收敛）， isometry（等距同构）更强，还要保两点之间的实际距离。用 Strang 的话说，满射 isometry（等距同构）把整个 metric space（度量空间）当作刚体整体搬动，所有点对距离原封不动，正如线性代数里的正交矩阵 $Q$ 满足 $\|Qx-Qy\|=\|x-y\|$。第一性原理的区分：拓扑等价（topologically equivalent）刻画连续性， isometry（等距同构）才刻画长度与刚性。例 13.41 给出清晰对照：$(0,1)$ 与 $(0,\infty)$ homeomorphism（同胚）（如 $x\mapsto x/(1-x)$）但不等距，前者 diameter（直径）是 $1$、后者 diameter（直径）无穷；$(0,1)$ 与 $(0,2)$ 也 homeomorphism（同胚）而不等距， diameter（直径） $1\ne2$ 直接否决任何保距双射。可见 diameter（直径）是等距不变量，却不是 homeomorphism（同胚）不变量。定义中映满（onto）的条件不可省：只保距而不满射只是嵌入，满射才保证逆也保距——对任意 $u,v$ 取 $x=h^{-1}(u),y=h^{-1}(v)$，则 $d(h^{-1}(u),h^{-1}(v))=d(x,y)=e(h(x),h(y))=e(u,v)$—— isometry（等距同构）因此成为 metric space（度量空间）范畴里的 isomorphism（同构）；当定义域等于值域、映射映到自身时，才进一步称为自同构/automorphism（自守）。与 CLRS 图算法里提到的图同构（graph isomorphism，顶点重排后边集完全相同的双射）类比更精确：图同构保邻接结构， isometry（等距同构）保距离结构，二者都是「保持各自核心结构的双射」，且都靠结构不变量（度数、距离分布）来否证。等距同构（isometry）的逆仍等距、复合仍等距，所以它在全体 metric space（度量空间）上给出 equivalence relation（等价关系）；同胚（homeomorphism）是更粗的 equivalence relation（等价关系），一个等距类里只有刚性相同的空间，一个 homeomorphism（同胚）类里则允许任意连续伸缩。把「刚体」与「橡皮」两把尺子分清楚之后，例 13.42–13.45 的等距构造就都归结为：找一个保距离的显式双射，或找一个距离不变量来否决。

---

设 $(X, d)$ 与 $(Y, e)$ 为 metric space（度量空间）。

若函数 $h$ 把 $X$ 映满（onto，映射到）$Y$，并且满足

```math
e\big(h(x),\, h(y)\big) = d(x, y)
```

对一切 $x, y \in X$ 成立，则称 $h$ 为 isometry（等距同构）。

若存在从其中一个空间到另一个空间上的满射 isometry（等距同构），则称这两个空间为 isometric（等距的）。一个性质若被 isometry（等距同构）所保持，则称为 metric property（度量性质）。
> <span style="color:#7f8c8d;">TBB §13.6, p.570</span>



<!-- page 587: 书页 571, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 571 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 571 — §13.6 续（等距同构 + 刚体运动注记）+ 图 13.3 + 例 13.41–13.44</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 例 13.44 教的是等距否证中的不变量侦察法：等距同构（isometry）必须保持有限点集的全部两两距离。TBB 的论证很妙：在 $(\mathbb{R}^2,d_\infty)$ 中取四点 $(\pm\frac12,\pm\frac12)$，任意两点（含对角两点）的 $d_\infty$ 距离都是 $1$，也就是说存在四个两两相距为 $1$ 的点；这四点可看成 $d_\infty$ 单位球面的顶点，构成一个每边长为 $1$ 的完全图 $K_4$。若存在 isometry（等距同构） $h:(\mathbb{R}^2,d_\infty)\to(\mathbb{R}^2,d_2)$，这四个点的像在欧氏平面里也必须两两相距 $1$。但欧氏平面中两两距离相等的点集最多只有 $3$ 个：三点构成正三角形后，第四点必须同时落在以这三个顶点为圆心的三个单位圆上；这三个圆两两相交于原三角形的顶点，但三者没有公共点（画图或用余弦计算即可验证），故第四个点无论放哪都会破坏与某个顶点的等距性。这个例子的结论是 $d_\infty$ 与 $d_2$ 不等距，尽管它们 topologically equivalent（拓扑等价）（例 13.33）—— topologically equivalent（拓扑等价）与等距的差距在此量化可见。这与 CLRS/图论里判断两图是否同构的策略同源：先找不变量（顶点度数、边数、距离分布），一个不变量对不上就绝对不可能同构。第一性原理：等距同构（isometry）不是逐点对照，而是保持整个「距离图」的嵌入结构，因此「最多能有几个点两两相距给定值」这类组合不变量成了最强有力的否定武器。这也解释为什么例 13.44 不直接构造映射：构造等距双射往往需要解坐标方程，而数出四点的组合结构只需一次观察。记住这个思路：证明两个空间不等距，通常比硬证等距容易——找到一个等距不变量不一致即可，这正是「否证优先于构造」的实战策略。

---

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 例 13.41 与 13.42 把 isometry（等距同构）和单纯 homeomorphism（同胚）的区别讲得很清楚：同胚（homeomorphism）只要求双向连续，等距还必须保距离数值。例 13.41 说任意两个非空开区间都 homeomorphism（同胚）：有界区间先仿射地映到 $(0,1)$，无界区间用 $\log$ 或 $x/(1-x)$ 之类与有界区间连接，再复合即可。但两个有界开区间 $(a,b)$ 与 $(c,d)$ 等距当且仅当 $b-a=d-c$：$h(x)=2x$ 把 $(0,1)$ 映到 $(0,2)$，是连续双射、逆也连续，所以是 homeomorphism（同胚），但 $|h(x)-h(y)|=2|x-y|$，距离被放大一倍，不是等距。无界情形要更细：$\mathbb{R}$ 与 $(0,\infty)$ 都「无限长」却不等距，因为 $\mathbb{R}$ 完备而 $(0,\infty)$ 不完备（$1/n$ 是 Cauchy 列但无极限）， completeness（完备性）也是等距不变量。例 13.42 用 $h(x)=x+1$ 把 $\mathbb{N}\cup\{0\}$ 平移到 $\mathbb{N}$（等价地，$x-1$ 把 $\mathbb{N}$ 映到 $\mathbb{N}\cup\{0\}$），这是平移这一刚体运动的离散版，把中学「全等」用严格语言抽象出来。第一性原理的好问题：有限集合上的 isometry（等距同构）是什么？答案不是任意重排，而是保距离的重排——对有限 metric space（度量空间），等距必为单射从而为双射，故必是某个置换（permutation，6.042J 里学过），但它必须保持所有点对距离。例如 $X=\{-1,0,1\}$ 取通常距离时，恒等与 $x\mapsto -x$ 是等距，而交换 $0,1$ 的置换会破坏 $d(-1,1)$ 与 $d(-1,0)$ 的匹配，不是等距。最后警惕一个常见过度推广：「 isometry（等距同构）=平移+旋转+反射」只在欧氏空间 $\mathbb{R}^n$ 里成立（那里满射等距由正交变换加平移组成）；一般 metric space（度量空间）里等距可以是各种保距离置换或更奇异的双射，根本没有「旋转」可谈。普遍成立的结论是：满射等距保持一切由距离定义的性质—— boundedness（有界性）、 diameter（直径）、 completeness（完备性）、 totally bounded（全有界）性，所以这些量都能用作否证等距的不变量。

---


<span style="color:#2471a3;font-weight:bold;">[figure]</span> 图 13.3．三角形 $T_1$、$T_2$ 与 $T_3$ 是 isometric（等距的）。

![图 13.3](data:image/png;base64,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RH+6UiIGFyUDpcJoSeyIogSQGkUJICZFicEGd6W777479qGqZXBRMlAqwLJly44++mgtiR1RlABSoygBxKQosSO6UkQDipKBUqdpSTRCUQJIjaIEEJOixNBWr149c+ZMXalgA4qSgVLnDGhJZ599tpbEjihKAKlRlABiUpRohK5UsP5Fqfadb6DUCVoSeSlKAKlRlABiUpRonK5UmP5FyUCp7bQkmqMoAaRGUQKISVEiL12pAPWiZKDUXloSrVCUAFKjKAHEpCjRHF2po+pFyUCpXbQkWqcoAaRGUQKISVGiFbpSh4SiNH36dAOl1mlJtIuiBJAaRQkgJkWJ1ulKbReK0vjx4w2UWqEl0V6KEkBqFCWAmBQl2kVXaqNQlN7+9rcbKDVHS6ITFCWA1ChKADEpSrSXrtQWoSgZKDVBS6JzFCWA1ChKADFNnTq19vvjU0899UZon2uvvbb20LXrrruGB/vhw4d/97vfjX3Zy2T69Onhu85AqXF33HHHqFGjwvfbW9/61okTJ15xxRWx/1Wgq0ybNq12uz72sY/FvuwAbKMoAcR0yCGHDINCPP/887Hve2mceOKJte+xD3zgA7EPUhqbNm2KfcGpir322iv2fQdgG0UJIKaf//zno0ePPv7440+Ezpg8efK+++47YcKEzZs3x77vpfHrX/967NixDzzwQOyDlMlxxx239957H3vssbGvPF3rU5/61P7773/LLbfEvuwAbKMoAQAAAJCPogQAAABAPooSAAAAAPkoSgAAAADkoygBAAAAkI+iBAAAAEA+ihIAAAAA+ShKAAAAAOSjKAEAAACQj6IEAAAAQD6KEgAAAAD5KEoAAAAA5KMoAZCW9evX9zbltddei312KsEVpRGbNm1q7p7UvPnmm7GPDwA7pygBkJAtW7aMOeCAEcOHN/Hli2eeGfv4dD9XlAZ996abmrsntS///eyzsY8PADunKAGQkF8/8UR4oBo3duz5X/7y92++edEDDyx78MGHH3por5EjwzcdP3nyo7/8Ze3LAwsX3vy97x09cWL4+G233BL7+HQ/V5QGffYznwk/7qdMmTL3yivvveeeJUuWLH/44a+cf369HNWuRO2eLF++fMH8+V+98MI9R4wIVyv22QGgIYoSAAn59re+VXug+n//9E8bN27s//FfPvJI/Rls3vXX9/+mTZs2TZowofbxF154odjDUkWuKI1444039hs1auyYMY89+uiAbzp16tRwT/bfZ58Bf7rtjttvr338vBkzCjwpADRPUQIgIVNOOukLn//84I9fM3du/XH96aefHvCt/3bTTUcdfnghB6TqXFEasXz58r1GjnzyN78Z8PGNGzeO2nPPcE/OmDZtwLdu2rRp7Jgxd9x+e1HHBICWKEoApGL9+vW1p6menp7B33T85MnhGezggw7q6+sb8K333nPPVy+8sJAzUmmuKA268oorrr7qqsEfX7x4cb08fv/mmwe/4KPHHPPKK690/oAA0AaKEgCpWLly5XY/0czatWtH7r57eAbb7p8HWTB//n/ef3/nD0jVuaI06Jqrr163bt3gj182a1a9KG33T0Ge86Uvdf50ANAeihIAqbvn7rvrz2B3/vSnsY8DA7miNOhvjj463JOJRx4Z+ywA0CpFCYDUXXjBBfXH9T//+c+xjwMDuaI04uWXX67fk/9/8cWxjwMArVKUAEjdEYcdFp7BJh97bOyzwHa4ojTiJz/+cb0oPbBwYezjAECrFCUAkva7556rP4Nt9zPdQlyuKA2afvbZ4Z7svcceGzZsiH0cAGiVogRA0r737/9ef1z/5SOPxD4ODOSK0oi+vr6xY8aEe3Lq1KmxjwMAbaAoAZC0z51+engGO2C//TZt2hT7ODCQK0ojnnrqqXp5vPGGG2IfBwDaQFECIF1vvvnm6H33Dc9gZ55xxk5fv2HDhsceffTfbrpp8aJFBRwPGr+ib7zxxgMLF86+/PKrrrii9pW+vr7CDkkKvjNvXr0o/ddvfzvEK2t3I1yVa+bOtXoDIGWKEgDpeuQXv6g/g912661DvPKlF1/85nXXnXjCCeHFC+bPL+yQVFmDV/T3v/vdsR//eP2VtS+nn3aaz6RTKadOmRJ+6A89+OAhXrZ69eqzzzprzuzZ3/rmN486/PDa6y+56KLCDgkAuShKAKTr6quuqj+B/+Gll3b6+jVr1tReOXL33Xt6ego4HjRyRWsfHzd27BVz5jy4dOniRYu+fO654fVzr7yy4NMSy8aNG/feY4/w4/6V888f4pWXz5pV/+nr1Vdf3X+ffWpveeqppwo5JgDkoygBkK5PHndceAb7yKRJjbz+scce++vf4P63f9vpg0HQyBX9x/POq93M/h+5eObM2lvGHHBA5w9IEhYvWlQvj0MvKDdv3tz/P4bd5e0/+UmHDwgAzVCUAEjUmjVrRu6+e3gGu2zWrEbecs3VV/sb3ClMg1f04YceGvCR3//+9+Fda9eu7fAZScKsSy8NP+K1C1O7Ng2+a8uWLYcdeqiNEgDJUpQASNTdCxbU/1/9JUuWNPKWMBjxuWwpRhNXNFi/fn3tLfuNGuXzc1fEMZMmhXtywic/2fi7vnHttbW3zJk9u3MHA4BWKEoAJOqCr3wlPION2muvv/zlLzt9/erVq0fuvvvofff1N7hTjLxXtC78GSifcbkiVq1aVS+P37j22kbe8vzzz597zjknnnBCrlIJAAVTlABI1GHjx4dnsM/8/d838vq77ryz9uLPf+5znT4YBHmvaNDX13fS3/3dUYcf3tvb27mzkY4f/+hH9aL0q1/9aohXPvPMM//8jW+cOnVq7ZWHjB27YsWKwg4JAE1QlABI0cqVK+vPYDfecEMjbzlvxozai79/882dPhtsbeqKBrfecssB++//22ee6dzZSMrZZ50V7skB++034BNvD/DnP/3pqaee+uF//MffHH107fV7jhjxxOOPF3ZOAMhLUQIgRZdcdFH9cf2BhQt3+vq+vr6DDzqo9uLnn3++gONB3isaPPnkkwd+6EOPPfpoR89GOl5++eW999gj3JPJxx7b4LvWrVs38cgja2/53Omnd/R4ANAKRQmA5Nx15531Z7Dal+/Mm7fTtzz99NO1V0444ogCjgdNXNGaF1988cjDDnto2bJOH49E9PT0nDJlSv2ejD3wwHXr1jX43gXz59fecviHP9zREwJAKxQlAFLR29t71he+cNThh9cfwOpfPnrMMWeeccadP/3pjt477/rray+76KtfLfLAVE0rV/RPr7768Y9+VE6qiB/98IenTpkyas89B9yTD40e/elTTjn3nHM2bNgw9H9D+GOVH5k0qZgDA0ATFCWAmF555ZXnnntu7dq1sQ9SelNOOqn29PWf998f+yCwHb29vZ86/ng5icatWbOm9nPajOnTYx8kIa+99lrtV8xVq1bFPggA2yhKANHUHjLf//73Dxs2bNy4cX19fbGPU2K1x4y9Ro7cc8SI2ldinwUG2rBhw6lTpw7ISS+++KK/640hrFixYsTw4Q8/9FDsgyTkuOOOq/2Kudtuu73wwguxzwLAXylKANHMmTNn2P+55557Yh+nxO6/777ao9fUk0+OfRAY6PXXXz9j2rQBOWn16tX/8OlP174p1qlIypYtW1auXLlp06b+H7zwggvOmzEj1pEStHz58vqvmF/84hdjHweAv1KUAKJ59tln3/KWt9R+c/y+972v8U/XymDnfOlLI4YPv2bu3NgHgYzNmzefecYZ++6994Qjjqh/OWz8+D1HjLh45szYpyMVc6+8svYz2MSjjvrFihVb//fa3Pid7/zj+eevX78+9tES8vrrr++xxx6hKC1atCj2cQD4K0UJIKYFCxbceOONDz/8cOyDlNKqVauu//a3p332s9s+NfJHPvKv//Ivjz/+eOxzwTazL7988OfwDl+e/M1vYp+OVPxixYoPjxsXLsakCRPOmDbtXqvV7XniiSdqv2L+4Ac/iH0QALZRlAAAILLe3t4XXnhh48aNsQ8CAI1SlAAAAADIR1ECAAAAIB9FCQAAAIB8FCUAAAAA8lGUAAAAAMhHUQIAAAAgH0UJAAAAgHwUJQAAAADyUZQAAAAAyEdRAgAAACAfRQkAAACAfBQlAAAAAPJRlAAAAADIR1ECAAAAIB9FCQAAAIB8FCUAAAAA8lGUAAAAAMhHUQIAAAAgH0UJAAAAgHwUJQAAAADyUZQAAAAAyEdRAgAAACAfRQkAAACAfBQlAAAAAPJRlAAAAADIR1ECAAAAIB9FCQAAAIB8FCUAAAAA8lGUAAAAAMhHUQIAAAAgH0UJAAAAgHwUJQAAAADyUZQAAAAAyEdRAgAAACAfRQkAAACAfBQlAAAAAPJRlAAAAADIR1ECAAAAIB9FCQAAAIB8FCUAAAAA8lGUAAAAAMhHUQIAAAAgH0UJAAAAgHwUJQAAAADyUZQAAAAAyEdRAgAAACAfRQkAAACAfBQlAAAAAPJRlAAAAADIR1ECAAAAIB9FCQAAAIB8FCUAAAAA8lGUAAAAAMhHUQIAAAAgH0UJAAAAgHwUJQAAAADyUZQAAAAAyEdRAgAAACAfRQkAAACAfBQlAAAAAPJRlAAAAADIR1ECAAAAIB9FCQAAAIB8FCUAAAAA8vkf/xMbcmLI2zUAAAAASUVORK5CYII=)

> <span style="color:#7f8c8d">*（它们作为平面的 subspace（子空间）彼此全等。）*</span>


注意， isometry（等距同构）正是保持距离的 homeomorphism（同胚）。因此，平面中两个全等的三角形，当被视作平面的 subspace（子空间）时，就是等距的 metric space（度量空间）。

<span style="color:#2471a3;font-weight:bold;">[note]</span> 注．我们在使用"刚体运动"（rigid motion）一词须稍加小心。考虑图 13.3 中的直角三角形。三角形 $T_1$ 与 $T_2$ 全等——满足 $h(T_1)=T_2$ 的 isometry（等距同构） $h$ 可以先作 translation（平移）$t$、再作 rotation（旋转）$r$：$h = r \circ t$。于是 $T_1$ 在平面内被移动到 $T_2$。但在 $\mathbb{R}^2$ 内并不存在把 $T_1$ 映到 $T_3$ 的此类运动（即平移与旋转的组合）。尽管如此，$T_1$ 与 $T_3$ 仍是等距的。你或许愿意演示一下如何构造 $T_1$ 与 $T_3$ 之间的一个 isometry（等距同构）。（$\mathbb{R}^3$ 到 $\mathbb{R}^3$ 的一个等距同构就能办到，但这并非必要；我们所需要的一切只是把 $T_1$ 映到 $T_3$ 的等距映射，该映射的定义域只需是 $T_1$ 本身，而不必是某个更大的空间。）请将这些说明与习题 13.6.44 及 13.6.45 作比较。

我们来看几个例子。

<span style="color:#2471a3;font-weight:bold;">[example]</span> 例 13.41　$\mathbb{R}$ 中任意两个开区间都是 homeomorphism（同胚）的。它们等距当且仅当长度（length）相同。$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.571</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> 例 13.42　$\mathbb{R}$ 的两个 subspace（子空间） $\mathbb{N}$ 与 $\mathbb{N}\cup\{0\}$ 是等距的。$(h(x)=x-1)$。$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.571</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> 例 13.43　下面是一个更有意思的等距空间例子。回忆我们在 §13.6.2 开头讨论过的 $\mathbb{R}^2$ 上的三个 metric（度量）$d_1$、$d_2$ 与 $d_{\infty}$。空间 $(\mathbb{R}^2,d_1)$ 与 $(\mathbb{R}^2,d_{\infty})$ 是等距的。这或许看起来有点出人意料，因为 identity map（恒等映射）并非 isometry（等距同构）。取而代之，取函数

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 这是用坐标变换证明等距的漂亮案例，务必吃透。$d_1$（曼哈顿距离）是横竖两段之和，$d_\infty$（切比雪夫距离）只看最大的一段，二者看似毫不相干，但 TBB 用线性映射 $h(x_1,x_2)=(x_1+x_2,\,x_1-x_2)$ 证明 $(\mathbb{R}^2,d_1)$ 与 $(\mathbb{R}^2,d_\infty)$ 等距。验证只需一条恒等式：令 $a=x_1-y_1$，$b=x_2-y_2$，则 $\max(|a+b|,|a-b|)=|a|+|b|$（按 $a,b$ 同号、异号分两类讨论），于是 $d_\infty(h(x),h(y))=|a|+|b|=d_1(x,y)$。注意若给 $h$ 乘上 $\frac12$，得到 $\frac12\begin{bmatrix}1&1\\1&-1\end{bmatrix}$，即 $2\times2$ Hadamard 矩阵（离散数学与编码理论里常见）的缩放版；它把距离缩为一半，只是 similarity（相似）而非等距，所以保距版本必须去掉那个 $\frac12$。从 Strang 的视角看，矩阵 $\begin{bmatrix}1&1\\1&-1\end{bmatrix}$ 各列正交且等长（列模 $\sqrt2$），等于正交矩阵乘 $\sqrt2$，作用在坐标上就是旋转加缩放；$d_1$ 的菱形单位球被 $h$ 恰好送到 $d_\infty$ 的正方形单位球。方法论收获：证明两个 metric space（度量空间）等距，常常不必笨拙地逐点验定义，而是找一个对齐两种距离视角的坐标变换，把度量几何问题化归为线性代数里的坐标旋转问题。最后区分两个概念：这里证的是 isometry（等距同构）（距离数值相等），比「度量等价」（诱导同一拓扑）强得多——例 13.33 已证三种度量 topologically equivalent（拓扑等价），但 $d_1$ 与 $d_2$ 并不等距（例 13.44 的等距不变量可以否决）， isometry（等距同构）是更精细的刚性分类。

---

```math
h(x_1,x_2)=\left(\frac{x_1+x_2}{2},\frac{x_1-x_2}{2}\right),\qquad (x_1,x_2)\in\mathbb{R}^2 .
```

我们把"$h$ 确为 isometry（等距同构）"的验证留作习题 13.6.50。$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.571</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> 例 13.44　然而 $(\mathbb{R}^2,d_2)$ 与 $(\mathbb{R}^2,d_{\infty})$ 并非等距。为看清这一点，注意那四个点 $\pm\tfrac12,\pm\tfrac12$ 中任意两点之间的 $d_{\infty}$ 距离都是 $1$；而由 isometry（等距同构）所得到的这些点的像，关于 $d_2$ 也应具有同样的性质，这是不可能的。（见习题 13.6.49。）$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.571</span>

---

<!-- page 588: 书页 572, §13.6 Functions（函数） -->
> <span style="color:#7f8c8d;"> p 572 ｜ §13.6 Functions（函数）</span>

> <span style="color:#7f8c8d">书页 572 — 例 13.45 + 嵌入 Embeddings + §13.6 习题区</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> embedding（嵌入）这个概念值得单独咀嚼。例 13.45 说 $\mathbb{R}$ 与 $\mathbb{R}^2$ 中的 $x$ 轴等距，但严格讲 $\mathbb{R}$ 并不等于那条 $x$ 轴：$x$ 轴的点是二维元组 $(x,0)$，$\mathbb{R}$ 的点是实数 $x$，身份不同，不能直接写 $\mathbb{R}\subset\mathbb{R}^2$。等距嵌入 $h:X\to Y$ 正是为弥合这种身份错位而设：它不要求 $X$ 是 $Y$ 的子集，只要求对一切 $x,y\in X$ 有 $d_Y(h(x),h(y))=d_X(x,y)$，于是 $X$ 与它的像 $h(X)\subset Y$ 等距，$h$ 把 $X$ 的距离结构原样复制进 $Y$。因此我们不说 $\mathbb{R}^2$ 包含 $\mathbb{R}$，而说它包含 $\mathbb{R}$ 的一个等距复制。第一性原理的洞察是：数学家把“子集”这个朴素直觉锤炼成“可嵌入”这个精确陈述——等距是 metric space（度量空间）之间的 equivalence relation（等价关系），它只保留距离结构，不保留点的具体身份；$x\mapsto(x,0)$ 就是最典型的嵌入。初学时容易觉得这种咬文嚼字多余，但若不区分，后续把 $\mathbb{R}$ 当 $\mathbb{R}^2$ 的子集来运算，会在维数、 norm（范数）、内积上处处碰壁；一旦改写成嵌入，命题就干净了：嵌入的复合仍是嵌入，$X$ 嵌入 $Y$、$Y$ 嵌入 $Z$ 则 $X$ 嵌入 $Z$。还要注意嵌入与 homeomorphism（同胚）的强度差异：同胚（homeomorphism）只保 open set（开集）结构，等距嵌入连距离数值都保，因此自动保持 Cauchy 性、 boundedness（有界性）等由距离定义的性质。这条思路在本章扮演地基角色：后文 §13.8 的 completion（完备化）定理正是证明，任何不完备空间都能等距嵌入一个更大的完备空间，并成为其中稠密 subspace（子空间），等于给抽象空间造一个“身份正确、性质更好”的副本。不妨把它理解成 CSAPP（《深入理解计算机系统》）里进程的地址空间：不同进程中同样的虚拟地址编号互不影响，各自在物理内存里有独立副本——编号相同、身份不同，正如 $\mathbb{R}$ 与 $x$ 轴上的 $(x,0)$；当然这个类比只取“同号不同身”这一点，虚拟地址到物理页的映射并不保持距离。嵌入是把跨空间的鸿沟翻译成同构复制的标准工具，后续许多存在性证明都靠它先把对象搬进好空间再操作。

---

<span style="color:#2471a3;font-weight:bold;">[example]</span> 例 13.45　$\mathbb{R}$ 与 $\{(x_1,x_2)\in\mathbb{R}^2 : x_2=0\}$ 是等距的。$(h(x)=(x,0))$。$\square$

> <span style="color:#7f8c8d;">TBB §13.6, p.572</span>

例 13.45 断言 real line（实数直线）与 $\mathbb{R}^2$ 中的 $x$ 轴是等距空间。于是空间 $\mathbb{R}^2$ 内部存在实数直线的一个 isometric copy（等距复制）。我们不能说 $\mathbb{R}^2$ 包含实数直线本身，只能说它包含实数直线的一个完全 identical（相同）的复制。为拥有一套语言来讨论此类情形，我们引入 embedding（嵌入）的概念。

### p572 嵌入（Embeddings）

度量空间（metric space） $X$ 到另一空间 $Y$ 的嵌入，是位于 $Y$ 中的空间 $X$ 的一个等距复制。于是我们有 $h(X)\subset Y$，且 $X$ 与 $h(X)$ 等距。即便这两个 metric space（度量空间）彼此不同、形式上可能不含任何公共元素，我们仍可借助嵌入概念，把其中一个设想为就实际目的而言就是另一个的 subspace（子空间）。

> <span style="color:#7f8c8d">*（本页其余部分为 §13.6 习题区（Exercises 13.6.46–13.6.53，含 Notes 330–331 提示），按约定跳过，不翻译、不收录。）*</span>



<!-- page 589: 书页 573, §13.7 Separable Spaces（可分空间） -->
> <span style="color:#7f8c8d;"> p 573 ｜ §13.7 Separable Spaces（可分空间）</span>

> <span style="color:#7f8c8d">书页 573　§13.7 Separable Spaces（可分空间）</span>

## p573 可分空间（Separable Spaces）

在先前各章对初等分析（elementary analysis）的研究中，我们偶尔会用到一个事实：有理数构成实数空间 $\mathbb{R}$ 的 dense subset（稠密子集）。这一事实之所以方便，有两个原因：第一，有理数远比实数更容易描述和处理；第二，它们构成一个 countable（可数）子集。一般而言，在 metric space（度量空间）理论中，一个 metric space（度量空间）内存在可数稠密集，会让许多论证变得简单得多。这引导我们引入下述术语。

<span style="color:#2471a3;font-weight:bold;">[definition]</span> <span style="color:#c0392b;font-weight:bold;">定义 13.46：</span> metric space（度量空间） $(X,d)$ 称为**separable（可分的）**，如果它拥有一个 countable dense subset（可数稠密子集）。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> separable（可分）本质上在说：这个空间用可数多个点就能逼近到头。严格定义是：度量空间（metric space） $X$ separable（可分），若存在可数子集 $D\subset X$ 使 $\overline{D}=X$。直觉上，把空间想成一片连续海面，可数稠密集就像密密麻麻撒在海面上的灯笼——任意一点（无论多刁钻）附近总有一盏灯，而灯的总数顶多可数。这里要抓住两个词：可数（countable，有限或与 $\mathbb{N}$ 一一对应）与稠密（dense，任意非空开球都与 $D$ 相交，等价于 $\overline{D}=X$）。注意“稠密”不等于“均匀”：灯笼可以有的地方密、有的地方疏，只要每个 open ball（开球）都不落空即可。$\mathbb{R}$ 的 separability（可分性）靠的就是你在 MIT 6.042J《计算机科学中的数学》里反复使用的 $\mathbb{Q}$：它可数（可列枚举），又在 $\mathbb{R}$ 中稠密（任意两个实数之间都夹着有理数）。这条“可数 + 稠密”配方带来一条重要方法论：可分（separable）空间里的许多证明可以先对可数点集证明，再用稠密逼近把结论搬到任意点，从而把不可数的问题降为可数问题。可数性的妙处在于它是“最小的无穷”：可数集能被 $\mathbb{N}$ 编号，于是可以在其上做枚举、归纳、对角化；很多构造一旦落到可数稠密集上，就变成可数个条件的联立。还要记得稠密点的选取不唯一：$\mathbb{Q}$ 与 $\mathbb{Q}+\sqrt2$ 都在 $\mathbb{R}$ 中稠密，灯笼的位置可以整片平移。它与 §13.12 的 compactness（紧致性）形成呼应：紧致讲用有限 open cover（开覆盖）就能罩住， separable（可分）讲用可数点就能逼近，二者都是把无限变成可控之物的策略，是 metric space（度量空间）理论里两把核心钥匙。更精确的联系是：紧 metric space（度量空间）必 separable（可分）（对每个 $\varepsilon=1/n$ 取有限网再取并集），而 separable（可分）只给可数骨架、不保证有限控制，所以 separable（可分）是比紧致弱得多的条件。留意一个埋伏：可分性（separability）是 topological property（拓扑性质）， compactness（紧致性）也是，但 completeness（完备性）不是——这个差异到 §13.8 会看得更清楚。

---

> <span style="color:#7f8c8d;">TBB §13.7, p.573</span>

一个 separable（可分）空间"不会太大"，它的含义是：某个可数集合可以用来逼近该空间的全体成员。要证明一个空间 separable（可分），我们必须证明存在某个可数稠密集。

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.47：</span> 实数空间 $\mathbb{R}$ 是 separable（可分）的。可取有理数集 $\mathbb{Q}$ 作为可数稠密集。（在 $\mathbb{R}$ 中还存在许多其他的可数稠密集。）$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.573</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.48：</span> 无理数空间 $\mathbb{R}\setminus\mathbb{Q}$ 是 separable（可分）的。作为可数稠密集，例如可取所有形如 $m\sqrt{2}/n$（其中 $m$、$n$ 为整数）的数构成的集合。（注意这一次我们不能取 $\mathbb{Q}$，因为它不是 $\mathbb{R}\setminus\mathbb{Q}$ 的子集。）$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.573</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.49：</span> 空间 $\mathbb{R}^n$ 是 separable（可分）的。取 $\mathbb{Q}^n$ 作为 countable dense subset（可数稠密子集）。$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.573</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.50：</span> 设 $X$ 是非空可数集，配备任意度量 $d$。则 $(X,d)$ 是 separable（可分）的。可取 $X$ 自身作为可数稠密集。$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.573</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.51：</span> Weierstrass 的一个著名定理断言：每个在区间 $[a,b]$ 上连续的函数都可以被 uniformly approximated（多项式一致逼近）。（见 10.8.4 节。）于是，给定这样的函数 $f$ 以及 $\varepsilon>0$，存在多项式 $p$，使得对所有 $x\in[a,b]$ 都有 $|f(x)-p(x)|<\varepsilon$。但任何这样的多项式 $p$ 本身，也可以仅仅通过调整它的每个系数，被一个具有 rational coefficients（有理系数）的多项式 $q$ 逼近，使得对所有 $x\in[a,b]$ 都有 $|p(x)-q(x)|<\varepsilon$。把二者合起来，我们就得到对所有 $x\in[a,b]$ 都有 $|f(x)-q(x)|<2\varepsilon$。于是，具有有理系数的多项式类 $P_q$ 在 $C[a,b]$ 中是稠密的。这里一如往常，$C[a,b]$ 配备度量

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 例 13.51 很惊人：函数空间 $C[a,b]$（$[a,b]$ 上一切连续函数，配 $\sup$ 度量）竟也是 separable（可分）的。证明分两步。先用 Weierstrass 逼近定理（TBB 第 10.8.4 节）把任意连续函数 $f$ 用某个多项式 $p$ 一致逼近到 $\varepsilon/2$ 之内。再把 $p$ 的每个系数微调成有理数，得到有理系数多项式 $q$：设 $M=\max_{x\in[a,b]}|x|$，$p$ 的次数为 $n$，则系数扰动对函数值的影响至多为 $\sum_{k}|\Delta a_k|\,M^k$，所以只要按次数和 $M$ 把每个 $|\Delta a_k|$ 取得足够小，就能让 $|p-q|<\varepsilon/2$，合起来 $|f-q|<\varepsilon$。这里务必注意：不能用 $(b-a)\cdot|\Delta系数|$ 这种与次数无关的界——高次项会把系数误差按 $M^k$ 放大，$[0,10]$ 上的 $x^{100}$ 就是反例。合起来，全体有理系数多项式构成可数集（它是 $\bigcup_n \mathbb{Q}^{n+1}$，可数个可数集的并），且在 $C[a,b]$ 中稠密，于是 $C[a,b]$ separable（可分）。这里藏着一条通用方法论：用更简单对象稠密逼近 + 把参数压进可数集，是构造可数稠密集的标准配方——第一步把无穷维问题压缩到有限维多项式 subspace（子空间）的并集，第二步再把每个有限维空间里的参数换成 countable dense subset（可数稠密子集）。CSAPP（《深入理解计算机系统》）里有它的影子：固定格式的 IEEE 浮点数只有有限多个，谈不上稠密；但若允许尾数与指数任意加长，全体二进制浮点数就是二进有理数，可数且在 $\mathbb{R}$ 中稠密，任何实数都能被它们任意逼近——这正是“可数稠密 + 可逼近”的工程近亲。最后对照例 13.54：$M[a,b]$（一切有界函数）不 separable（可分），而 $C[a,b]$ separable（可分）——“连续”这一约束砍掉了不可数个相互独立的自由度，只留下可数控制权，可见 separability（可分性）对函数空间是相当苛刻又恰到好处的条件。

---

```math
d(f,g)=\max_{a\le t\le b}|f(t)-g(t)| .
```

注意 $P_q$ 是可数的，所以 $C[a,b]$ 拥有一 countable dense subset（可数稠密子集），从而是 separable（可分） metric space（度量空间）。$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.573</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.52：</span> 收敛实数列的空间 $c$ 是空间 $\ell_\infty$ 的一个 separable（可分） subspace（子空间）（而 $\ell_\infty$ 本身不可分，我们稍后论证这一点）。为看出 $c$ separable（可分），设 $A_n$ 表示所有形如

```math
(r_1,\,r_2,\,r_3,\,\dots,\,r_{n-1},\,r_n,\,r_n,\,r_n,\,\dots)
```

的序列之集，其中每个 $r_1,r_2,\dots,r_n$ 都是有理数。设

```math
A=\bigcup_{n=1}^\infty A_n .
```

你可以验证（习题 13.7.2）$A$ 是 $c$ 的一个 countable dense subset（可数稠密子集）。$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.573</span>

<!-- page 590: 书页 574, §13.7 Separable Spaces（可分空间） -->
> <span style="color:#7f8c8d;"> p 574 ｜ §13.7 Separable Spaces（可分空间）</span>

> <span style="color:#7f8c8d">书页 574　§13.7 可分空间（接上）</span>

我们往往可以通过展示一个 uncountable disjoint family of open sets（不可数不相交 open set（开集）族）来证明一个空间不 separable（可分）。由于一个稠密集必须与每个非空 open set（开集）相交，因此不可能存在可数稠密集。

### p574 一些不可分例子（Some Nonseparable Examples）

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.53：</span> 任何配备 discrete metric（离散度量）的不可数集 $X$ 都是不 separable（可分）的，因为每个 singleton set（单点集）都是 open set（开集）。没有可数集合能够是稠密的。$\square$

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 这里 TBB 交付了一个证明不 separable（可分）的通用武器库，可称为不可数不相交 open ball（开球）模板：要证 $X$ 不 separable（可分），就找出一族不可数个两两不相交的 open ball（开球）。理由是：若 $D$ 稠密，则 $D$ 必须与每个 open ball（开球）相交；而这些 open ball（开球）两两不相交，所以 $D$ 要在每个球里各取一个点，元素个数至少不可数——这与 separable（可分）要求的可数稠密集直接矛盾。使用模板时不必苛求所有 open ball（开球）半径相同，只要彼此不相交即可；隔离越强，可数逼近越不可能。三个例子是同一模板的三种变体。例 13.53：离散度量（discrete metric）下任意两个不同点的距离都是 $1$，于是每个单点 $\{x\}=B(x,1/2)$ 都是 open ball（开球），点集本身不可数即得。例 13.54：给 $[a,b]$ 的每个子集 $A$ 一个 characteristic functions（特征函数） $\chi_A$，任意两个不同 characteristic functions（特征函数）在 $\sup$ 度量下距离为 $1$，于是以它们为心、半径 $1/2$ 的 open ball（开球）互不相交，而子集个数不可数，故 $M[a,b]$ 不 separable（可分）。例 13.55：$\ell_\infty$ 中全部 $0/1$ 二元序列之间距离为 $1$，其个数与 $\mathbb{R}$ 的二进小数一样不可数，同样的构造切断可数逼近。这与 MIT 6.042J 里用 Cantor 对角化证明 $\mathbb{R}$ 不可数是同一条思想主干：只要能造出一堆彼此隔离（距离为 $1$ 或互不相交）的不可数个成员，任何可数集都无法在每个成员处插一脚，可数稠密自然无望。模板还可与全有界（totally bounded）对照：全有界（totally bounded）要求对每个 $\varepsilon>0$ 都存在有限 $\varepsilon$-网，而模板造出的恰是不可数互斥 open ball（开球），二者天然对立——这也解释了为什么紧 metric space（度量空间）（totally bounded（全有界） + 完备）一定 separable（可分），而模板正是给不 separable（可分）空间开具的诊断书。

---

> <span style="color:#7f8c8d;">TBB §13.7, p.574</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.54：</span> 考虑配备上确界度量（sup metric，见例 13.11）的、定义在 $[a,b]$ 上的 bounded functions（有界函数）空间 $M[a,b]$。该空间比 separable（可分） subspace（子空间） $C[a,b]$ 更大。为看出此空间不 separable（可分），注意：若 $f$ 与 $g$ 是不同集合的 characteristic functions（特征函数），则 $d(f,g)=1$。$[a,b]$ 有不可数个互异子集，故空间 $M[a,b]$ 含有不可数个互不相交的 open ball（开球），因此是不 separable（可分）的。$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.574</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.55：</span> 有界序列空间 $\ell_\infty$ 不 separable（可分）。为看出这一点，设 $A=\{\{x_i\}: x_i=0 \text{ 或 } x_i=1\}$。这个集合是 $\ell_\infty$ 的一个不可数子集。若 $x,y\in A$ 且 $x\ne y$，则 $d(x,y)=1$。于是族

```math
\{B(x,1/2): x\in A\}
```

是 $\ell_\infty$ 中一个不可数的互不相交 open ball（开球）族。$\ell_\infty$ 中任何稠密集都必须与该族中的每个球相交，因此必然不可数。$\square$

> <span style="color:#7f8c8d;">TBB §13.7, p.574</span>

任何与与 separable（可分） metric space（度量空间） topologically equivalent（拓扑等价）的空间本身也必然 separable（可分）。我们可以从一个关于"稠密集在连续映射下如何被保持"的、略更一般的陈述中得到这一点。

### p574 可分性是一种拓扑性质（Separability Is a Topological Property）

<span style="color:#2471a3;font-weight:bold;">[theorem]</span> <span style="color:#c0392b;font-weight:bold;">定理 13.56：</span> 设 $(X,d)$ 与 $(Y,e)$ 是 metric space（度量空间），且设 $f:X\to Y$ 是 continuous function（连续函数）。若 $D$ 在 $X$ 中稠密，则集合 $f(D)$ 在 $f(X)$ 中稠密。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 定理 13.56 与推论 13.57 把 separability（可分性）托举成 topological property（拓扑性质），技术核心是连续映射把稠密集映成稠密集。证明的关键是像与原像的换序：设 $V$ 是 $f(X)$ 中的 open set（开集），按 subspace（子空间）拓扑可写成 $V=W\cap f(X)$，其中 $W$ 是 $Y$ 中 open set（开集）；因 $f$ 连续，$f^{-1}(W)$ 是 $X$ 中 open set（开集），且 $f^{-1}(V)=f^{-1}(W)$；又因 $D$ 在 $X$ 中稠密，必有 $x\in D$ 落入 $f^{-1}(V)$，于是 $f(x)\in V\cap f(D)$。这一步把像空间的 open set（开集）逆向拉回原空间，让稠密性在原像一侧发力—— open set（开集）的原像仍是 open set（开集），这个连续性的等价刻画现在成了传递 topological property（拓扑性质）的引擎。逻辑迁移干净利落：$D$ 在 $X$ 中稠密，经连续 $f$，得到 $f(D)$ 在 $f(X)$ 中稠密；若 $D$ 可数，$f(D)$ 也可数，于是 separability（可分性）被连续映射保持。推论随之而来：可分性（separability）在 homeomorphism（同胚）下不变，因而不依赖具体度量、只依赖 open set（开集）结构，是 topological property（拓扑性质）。这里务必警惕一个常见陷阱：可分（separable）、紧致、连通等都是 topological property（拓扑性质），但 completeness（完备性）不是——$\mathbb{R}$ 与 $(0,1)$ homeomorphism（同胚），前者完备后者不完备，可见 completeness（完备性）依赖度量本身，不能放进同一检验流程。把“性质在 homeomorphism（同胚）下不变”当作模板来检验，是贯穿本章（separable（可分）、紧致、连通等）的高频动作，值得背下来。这条传递引理还提示一种通用技术：凡 topological property（拓扑性质），都可尝试用连续映射的前推或后拉来搬运；凡度量性质，搬运时则要检查距离是否被保持。等距嵌入比连续映射更强，因而既传递 separability（可分性），也传递 completeness（完备性）——这是后文 completion（完备化）定理的伏笔。

---

> <span style="color:#7f8c8d;">TBB §13.7, p.574</span>

<span style="color:#2471a3;font-weight:bold;">[proof]</span> <span style="color:#c0392b;font-weight:bold;">证明：</span> 设 $V$ 是 $f(X)$ 中的非空 open set（开集）。由于 $f$ 连续，集合 $U=f^{-1}(V)$ 在 $X$ 中是 open set（开集）。由于 $D$ 在 $X$ 中稠密，存在 $x\in D\cap U$。于是 $f(x)\in V$。由此可知 $f(D)$ 在 $f(X)$ 中稠密。$\square$

<span style="color:#2471a3;font-weight:bold;">[corollary]</span> <span style="color:#c0392b;font-weight:bold;">推论 13.57：</span> 若 $(X,d)$ 是 separable（可分） metric space（度量空间），且 $(Y,e)$ 与 $(X,d)$ homeomorphic（同胚），则 $(Y,e)$ 也 separable（可分）。于是， separability（可分性）是 metric space（度量空间）的一种 topological property（拓扑性质）。

> <span style="color:#7f8c8d;">TBB §13.7, p.574</span>

> <span style="color:#7f8c8d">*（本页剩余部分为 §13.7 习题区，含习题 13.7.1–13.7.3，按约定跳过，不翻译不收录。）*</span>



<!-- page 591: 书页 575, §13.8 Complete Spaces（完备空间） -->
> <span style="color:#7f8c8d;"> p 575 ｜ §13.8 Complete Spaces（完备空间）</span>

> <span style="color:#7f8c8d">书页 575</span>

> <span style="color:#7f8c8d">*（书页 575 上半部分为 §13.7 习题区，含习题 13.7.4–13.7.11，按约定跳过。）*</span>


## p575 §13.8 完备空间（Complete Spaces）

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 这里 TBB 交给你一条可直接复用的三步 completeness（完备性）证明模板，务必固化。第一步猜极限候选：对每个 $t$ 取逐点极限，得到候选函数 $f_0$——逐点极限只是“猜测”，它提示候选者是谁。为什么允许先逐点猜测？因为逐点极限最容易算，而度量收敛的极限必然同时是逐点极限，先逐点后验证是安全的侦查顺序；若逐点极限不存在，序列在大多数函数度量下都无望收敛。第二步验证候选者真属于所在空间：这是本质一步，要依赖 Cauchy 性而非逐点极限性。例如在 $M[a,b]$ 中要证 $f_0$ 有界：取 $N$ 使 $n,m\ge N$ 时 $|f_n-f_m|<1$，固定 $n$ 让 $m\to\infty$ 得 $|f_n-f_0|\le1$，于是 $f_0$ 被 $f_n$ 的 boundedness（有界性）控制；在 $C[a,b]$ 中则要证 $f_0$ 连续。第二步最容易漏：很多同学默认极限函数自动继承 boundedness（有界性）、连续性，但那需要 uniform convergence（一致收敛）或 Cauchy 条件支撑，逐点极限并不继承这些性质。第三步验证收敛是那个度量下的收敛：$\sup$ 度量下就是 uniform convergence（一致收敛），必须对全区间同步逼近，不能只停在 pointwise convergence（逐点收敛）。例 13.62 强调第二步的本质性：$P[0,1]$ 中的多项式序列 $\sum_{k=0}^{n}t^k/k!$ pointwise convergence（逐点收敛）到 $e^t$，但 $e^t$ 不是多项式——候选者越出空间正是不完备的根源。注意这里还必须说明该序列按 $\sup$ 度量是 uniform convergence（一致收敛）（从而 Cauchy）的：Taylor 余项在 $[0,1]$ 上一致趋于零；单说 pointwise convergence（逐点收敛）不足以在 $\sup$ 度量下构成 Cauchy 列。三步法的核心洞见是：候选来自逐点、归属靠 Cauchy、收敛靠度量，三者各司其职。这与数值分析课程中的 fixed point（不动点）迭代思路相近：先凭直觉给候选初值（第一步），再验证候选落在合法区间且迭代映射把区间映回自身（第二步），最后用压缩性验证迭代稳定逼近真实解（第三步）。套过例 13.63 一遍，这套模板就能内化。

---

在第二章研究序列时我们引入了实数 Cauchy sequence（Cauchy 序列）的概念，并证明了每个这样的序列都收敛到某个实数。

在第九章研究 uniform convergence（一致收敛）时我们看到，对函数的一致 Cauchy sequence（一致 Cauchy 序列）也有类似的结论成立（定理 9.12）。

序列的这一概念——即 Cauchy sequence（Cauchy 序列）——可以在任一 metric space（度量空间）中被定义。

<span style="color:#2471a3;font-weight:bold;">[definition]</span> **定义 13.58（Definition 13.58）**：设 $(X,d)$ 是 metric space（一个 metric space（度量空间）），$\{x_k\}$ 是 $X$ 中的序列。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> Cauchy 序列是本章最精妙的定义之一，值得用第一性原理彻底理解它的动机：判断一个序列“该不该收敛”，却完全不给出极限候选。定义只要求：对任意 $\varepsilon>0$，存在指标 $N$，使 $m,n\ge N$ 时 $d(x_m,x_n)<\varepsilon$——尾巴上任意两点的距离能任意小，不必知道它们逼近谁。注意“任意两点”比“相邻两项之差缩小”强得多：相邻项趋近只能说明步伐变小，尾部若在多个位置间来回跳动，相邻差仍可趋近零而序列不是 Cauchy。这在计算上极其务实：你在 CSAPP（《深入理解计算机系统》）里做浮点迭代时，常常只能监测到相邻迭代值之差在缩小，却永远猜不出精确目标值——Cauchy 条件正是对这种“自持收敛”的数学化。从 CLRS《算法导论》二分搜索的视角看，对任意 $\varepsilon>0$ 存在 $N$ 这层结构，就像二分循环里的终止阈值：指标 $N$ 依赖 $\varepsilon$，是任意逼近的节奏控制器。请务必把 Cauchy 与收敛严格区分：收敛需要预先给定的极限存在且属于背景空间，Cauchy 只要求内部自洽。收敛序列（convergent sequence）必为 Cauchy（三角不等式一步可得），但反过来只在完备空间成立—— completeness（完备性）就是“Cauchy 必有极限”。在 $\mathbb{R}$ 中两者等价（Cauchy 判别法），但这依赖实数的 completeness（完备性）；在一般 metric space（度量空间）里，Cauchy 未必有极限。例 13.61 的 $\mathbb{Q}$ 中，逼近 $\sqrt2$ 的有理数列是 Cauchy 列却无极限——自洽并不必然等于落地。这个自洽但不落地的张力，正是本节稍后 completion（完备化）定理（定理 13.66）要缝补的漏洞：完备化（completion）正是把 Cauchy 序列本身当作新空间的点，让每个“该收敛”的序列都获得一个落点。

---

若对每个 $\varepsilon > 0$ 都存在 $N \in \mathbb{N}$，使得当 $m \geq N$ 且 $n \geq N$ 时都有 $d(x_n, x_m) < \varepsilon$，则称该序列为 Cauchy 序列。

> <span style="color:#7f8c8d;">TBB §13.8, p.575</span>

定义中的这一表述等价于如下要求：当 $m, n \to \infty$ 时 $\lim d(x_m, x_n) = 0$。

```math
\lim_{m,n \to \infty} d(x_m, x_n) = 0.
```

<!-- page 592: 书页 576, §13.8 Complete Spaces（完备空间） -->
> <span style="color:#7f8c8d;"> p 576 ｜ §13.8 Complete Spaces（完备空间）</span>

> <span style="color:#7f8c8d">书页 576</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.59（Example 13.59）**：在 metric space（度量空间） $M[a,b]$ 中，序列 $\{f_k\}$ 是 Cauchy 序列当且仅当函数序列 $\{f_k\}$ 依照定义 9.11 是一致 Cauchy 的。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 完备空间的定义——每个 Cauchy 序列都收敛到空间内的点——实际上是对 $\mathbb{R}$ 既有性质的一次提炼再泛化。你在 TBB 第一章把 $\mathbb{R}$ 的 completeness（完备性）解释为 least upper bound property（最小上界性质），这里给出等价的第二种说法：Cauchy 收敛。这两者是同一条性质的两副面孔：最小上界性质（least upper bound property）讲界限必有确界，Cauchy 收敛讲自洽必有归宿；在 $\mathbb{R}$ 上它们严格等价（等价性的证明还要用到 Archimedean 性质，TBB 已给出完整链条）。例 13.59 是漂亮的回扣：$M[a,b]$ 中的 Cauchy 序列正是第九章定义 9.11 的一致 Cauchy 列，而定理 9.12 保证一致 Cauchy 必 uniform convergence（一致收敛），其一致极限仍是有界函数，所以 $M[a,b]$ 完备——你早就无意中证明了 $M[a,b]$ 完备，只是当时没意识到那个概念叫完备。同一命题换了坐标，意义完全不同：定理 9.12 当时被读作“uniform convergence（一致收敛）的判别法”，现在重读为“$M[a,b]$ 的 completeness（完备性）”。这提示一个重要的学习元方法：每遇到一个新定义，先问“我过去有没有已经证明过它的特例”，往往能把新概念立刻锚定在旧经验上。完备性（completeness）不是孤立的新定义，而是把实数 completeness（完备性）、 uniform convergence（一致收敛）保证等多个收敛结论统一收编进一个抽象框架。可以预见，完备 + 紧致将是后续许多定理（contraction map（压缩映射） fixed point（不动点）定理、Cantor 交集定理等）共同的舞台道具：紧致提供有限性，完备提供极限的落点，两者配合才能让迭代、逼近类证明落地。不过要提醒一句：完备性（completeness）不是 topological property（拓扑性质）， homeomorphism（同胚）可能破坏它（$\mathbb{R}$ 与 $(0,1)$ 同胚而完备性不同），所以凡涉及完备的论证都必须盯住度量本身，而不能只依赖 open set（开集）结构。

---

因此定理 9.12 可以被解释为：$M[a,b]$ 中每个 Cauchy 序列都在 $M[a,b]$ 中收敛。$\square$

> <span style="color:#7f8c8d;">TBB §13.8, p.576</span>

并非在一般的 metric space（度量空间）中所有 Cauchy 序列都会收敛。

这一性质在实数直线上成立，而例 13.59 表明它在空间 $M[a,b]$ 中也成立。

确实具有这一性质的 metric space（度量空间）被称作是 complete（完备的）。

我们此前已经用过这个词来描述实数的一个性质。

事实上，$\mathbb{R}$ 的 completeness（完备性）——我们在第一章中用 least upper bound property（最小上界性质）来解释它——恰好等价于 Cauchy 序列收敛这一事实。

<span style="color:#2471a3;font-weight:bold;">[definition]</span> **定义 13.60（Definition 13.60）**：一个 metric space（度量空间） $(X,d)$ 是完备的，如果 $X$ 中每个 Cauchy 序列都收敛（到 $X$ 中的某个元素）。

> <span style="color:#7f8c8d;">TBB §13.8, p.576</span>

我们知道 $\mathbb{R}$ 与 $M[a,b]$ 都是完备的。

下面来看几个不完备的常见例子，并考察它们为何不完备。

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.61（Example 13.61）**：带 $\mathbb{R}$ 之通常度量的空间 $\mathbb{Q}$ 不是完备的。

$\mathbb{Q}$ 中每个 Cauchy 序列确实收敛到某个实数，但未必收敛到 $\mathbb{Q}$ 中的元素。

例如，序列 $\{(1 + 1/n)^n\}$ 是一个有理数的 Cauchy 序列，却不在 $\mathbb{Q}$ 中收敛。$\square$

> <span style="color:#7f8c8d;">TBB §13.8, p.576</span>

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.62（Example 13.62）**：带上确界度量（sup metric）的 $[0,1]$ 上多项式空间 $P[0,1]$ 不是完备的。

例如，序列 $\{p_k\}$ 中

```math
p_k(t) = 1 + t + \frac{t^2}{2} + \cdots + \frac{t^k}{k!}
```

在 $[0,1]$ 上 uniform convergence（一致收敛）到函数 $e^t$。

这源于 10.3 节对幂级数 uniform convergence（一致收敛）的研究。

因此 $\{p_k\}$ 是空间 $M[0,1]$ 中的 Cauchy 序列（习题 13.8.1）。

于是它也是 $M[0,1]$ 的 subspace（子空间） $P$ 中的 Cauchy 序列。

但 $\{p_k\}$ 并不在 $P$ 中收敛，因为函数 $e^t$ 不是多项式。$\square$

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 例 13.62 是理解「不完备」最干净的教科书范例。在 $[0,1]$ 上带确界度量 $d(f,g)=\sup_{t\in[0,1]}|f(t)-g(t)|$ 时，多项式列 $p_k(t)=1+t+\frac{t^2}{2!}+\cdots+\frac{t^k}{k!}$ 是 $e^t$ 的 Taylor 部分和。由第 10 章的幂级数理论，$e^t$ 的级数在 $[0,1]$ 上 uniform convergence（一致收敛），所以 $(p_k)$ 在 $M[0,1]$（$[0,1]$ 上的有界函数空间）里是 Cauchy 列，也收敛到 $e^t$；用 Taylor 余项可写成 $\sup_{t\in[0,1]}|e^t-p_k(t)|\le\frac{e}{(k+1)!}\to0$。也可以完全不依赖极限地按 Cauchy 定义直接检验：$\sup_{t\in[0,1]}|p_m(t)-p_n(t)|\le\sum_{j=n+1}^{m}\frac1{j!}$，右端随 $m,n\to\infty$ 趋于 $0$。关键区分由此浮现：这同一个序列在 subspace（子空间） $P[0,1]$（全体多项式，度量是 $M[0,1]$ 度量的限制）里**仍然是 Cauchy 列**，因为 Cauchy 性只由距离与序列本身决定，与空间里有哪些对象无关；但它**不在** $P[0,1]$ 里收敛，因为极限 $e^t$ 不是多项式。换句话说，Cauchy 性由度量决定，收敛性还要看 limit point（极限点）是否落在所在集合里：同一个序列放进 $M[0,1]$ 就收敛，放进 $P[0,1]$ 就「该收敛却无处可去」。下面的定理 13.64 给出一般判定：$P$ 是完备空间 $M[0,1]$ 的非闭子集，故不可能完备；其闭包（closure）补上的正是 $e^t$ 这类非多项式的一致极限。由 Weierstrass 逼近定理，$[0,1]$ 上每个连续函数都是多项式的确界度量极限，所以 $\overline P=C[0,1]$，这正是 $P$ 的完备化（completion，例 13.67）。注意不完备不是说所有 Cauchy 列都逃逸：$P[0,1]$ 里常数列或收敛到多项式的列照样收敛，不完备只要求存在至少一条 Cauchy 列逃出集合。第一性原理：完备性（completeness）就是在问「 limit point（极限点）会不会逃出门槛」；把逃出去的点全部收回，得到的就是唯一的最小完备扩张。这个例子也是逼近论与泛函分析的共同起点：完备化（completion）把「近似工具」（多项式）扩充成「近似对象的全体极限」（连续函数）。

> <span style="color:#7f8c8d;">TBB §13.8, p.576</span>

### p576 §13.8.1 完备性证明（Completeness Proofs）

我们怎样才能证明给定的 metric space（度量空间） $(X,d)$ 是完备的呢？

有时可以应用某些定理（例如本节后文出现的定理 13.64）来给出证明。

但更多时候我们必须直接用定义，直接证明 $X$ 中每个 Cauchy 序列都在 $X$ 中收敛。

这可以通过对 $X$ 中任意的 Cauchy 序列 $\{x_k\}$ 施行如下步骤来完成。

1. 找出该序列极限的一个自然「候选」$x_0$。

2. 证明这个候选者确实属于空间 $X$。

3. 验证 $x_k \to x_0$。



<!-- page 593: 书页 577, §13.8 Complete Spaces（完备空间） -->
> <span style="color:#7f8c8d;"> p 577 ｜ §13.8 Complete Spaces（完备空间）</span>

> <span style="color:#7f8c8d">书页 577</span>

了解到第（2）步是本质性的是很重要的。

例如，正如我们在例 13.61（Example 13.61）中所观察到的，序列 $\{(1 + 1/n)^n\}$ 是空间 $\mathbb{Q}$ 中的 Cauchy sequence（Cauchy 序列），它具有一个自然的极限候选者，即数 $e$，但 $e$ 并不属于 $\mathbb{Q}$。

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.63（Example 13.63）**：为了说明这一过程如何运作，让我们严格用这些步骤给出 $M[a,b]$ complete（完备）的直接证明。

（在例 13.59 中我们已将此作为定理 9.12（Theorem 9.12）的一个推论得到；现在我们可以反过来把定理 9.12 作为 $M[a,b]$ 完备性的一个推论来获取。）

回忆此处的度量是 sup metric（上确界度量）

```math
d(f, g) = \sup_{a \leq t \leq b} |f(t) - g(t)|,
```

收敛性归结为我们在第九章中所称的 uniform convergence（一致收敛）。

设 $\{f_k\}$ 是 $M[a,b]$ 中的一个 Cauchy 序列。

**第 1 步。** 我们希望为极限找到一个自然的候选者。

对 uniform convergence（一致收敛）含义稍作反思，就会想到对每个 $t \in [a,b]$ 考虑形如 $\lim_{k \to \infty} f_k(t)$ 的极限。

我们观察到，对每个 $t \in [a,b]$，序列 $\{f_k(t)\}$ 都是实数的一个 Cauchy 序列。

这可由下列不等式立即推出：

```math
|f_n(t) - f_m(t)| \leq \sup_{a \leq s \leq b} |f_n(s) - f_m(s)| = d(f_n, f_m).
```

由于 $\mathbb{R}$ 是完备的，所以对每个 $t \in [a,b]$，

```math
f_0(t) = \lim_{k \to \infty} f_k(t)
```

都存在。

这个极限在 $[a,b]$ 上定义了一个函数 $f_0$。

函数 $f_0$ 就是我们的候选者。

**第 2 步。** 我们必须验证 $f_0 \in M[a,b]$。

为此，我们必须证明 $f_0$ 是 bounded function（一个有界函数）。

注意到，$f_0$ 按其定义是有界函数序列的 pointwise limit（逐点极限），这一事实本身并不能保证 $f_0$ 有界。

正是 $\{f_k\}$ 是 Cauchy 序列这一事实保证了 $f_0$ 有界。

为看清这一点，选取 $N \in \mathbb{N}$ 使得对所有 $m, n \geq N$ 都有 $d(f_m, f_n) < 1$。

则对所有 $m \geq N$ 以及 $t \in [a,b]$ 有 $|f_N(t) - f_m(t)| \leq 1$。

让该不等式中的 $m \to \infty$，我们看到对所有 $t \in [a,b]$ 有 $|f_N(t) - f_0(t)| \leq 1$。

由于 $f_N \in M[a,b]$，$f_N$ 有界，比方说对所有 $t \in [a,b]$ 有 $|f_N(t)| \leq A$。

于是对所有 $t \in [a,b]$ 有 $|f_0(t)| \leq A + 1$，故 $f_0$ 有界，从而它是 $M[a,b]$ 的一个成员。

**第 3 步。** 我们必须证明在空间 $M[a,b]$ 中 $f_k \to f_0$；也就是说，在 $[a,b]$ 上 $f_k \to f_0$ 一致成立。

同样，仅仅知道逐点地 $f_k \to f_0$ 是不够的。

我们利用 pointwise convergence（逐点收敛）来得到候选者，深知倘若存在极限，那它必定是逐点极限。

因此我们仍需验证该收敛是 uniform convergence（一致收敛）。

设 $\varepsilon > 0$。

由于 $\{f_k\}$ 是 $M[a,b]$ 中的 Cauchy 序列，故存在 $N \in \mathbb{N}$，使得若 $n \geq N$，

```math
d(f_n, f_N) \leq \frac{\varepsilon}{2},
```

<!-- page 594: 书页 578, §13.8 Complete Spaces（完备空间） -->
> <span style="color:#7f8c8d;"> p 578 ｜ §13.8 Complete Spaces（完备空间）</span>

> <span style="color:#7f8c8d">书页 578</span>

也就是说，

```math
|f_N(t) - f_n(t)| < \frac{\varepsilon}{2} \tag{7}
```

对所有 $t \in [a,b]$ 成立。

于是，对所有 $t \in [a,b]$，

```math
|f_N(t) - f_0(t)| = \lim_{m \to \infty} |f_N(t) - f_m(t)| \leq \frac{\varepsilon}{2} \tag{8}
```

由（7）和（8）推出，对 $n \geq N$ 且 $t \in [a,b]$，有

```math
|f_n(t) - f_0(t)| \leq |f_n(t) - f_N(t)| + |f_N(t) - f_0(t)| < \varepsilon.
```


这就证明了在 $[a,b]$ 上 $f_k \to f_0$ 一致成立。$\square$

> <span style="color:#7f8c8d;">TBB §13.8, p.577</span>

### p578 §13.8.2 完备空间的子空间（Subspaces of a Complete Space）

现在假设我们想要证明空间 $C[a,b]$ 是完备的。

我们本可以像处理 $M[a,b]$ 那样来论述，但将 $C[a,b]$ 视为完备空间 $M[a,b]$ 的一个 subspace（子空间）更为简便。

一个 subspace（子空间）应当具备何种性质，才能使它自身也是完备的呢？

定理 13.64（Theorem 13.64）给出了答案，并且是检验我们可能遇到的许多空间之 completeness（完备性）的一个有用工具。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 定理 13.64 是本章最该刻进脑子的双向等价：设 $X$ 完备、$Y\subset X$ 是 subspace（子空间），则 $Y$ 完备当且仅当 $Y$ 在 $X$ 中闭。它把序列式的 completeness（完备性）翻译成了拓扑式的闭性。两个方向互为镜像。$(\Rightarrow)$ 若 $Y$ 闭，任取 $Y$ 中 Cauchy 列 $(y_n)$：先在完备的 $X$ 中拿到极限 $x_0$，再由闭性保证 $x_0\in Y$（closed set（闭集）装得住自己序列的 limit point（极限点））。$(\Leftarrow)$ 若 $Y$ 完备，任取 $Y$ 在 $X$ 中的 cluster point（聚点）$x_0$，由 limit point（聚点）定义对每个 $n$ 可取 $y_n\in Y\cap B(x_0,1/n)$，于是 $(y_n)\to x_0$；收敛列必为 Cauchy 列，而 $Y$ 中度量就是 $X$ 度量的限制，故 $(y_n)$ 在 $Y$ 中也是 Cauchy 列；借 $Y$ 的 completeness（完备性），$(y_n)$ 在 $Y$ 内有极限 $y_0\in Y$；再由 $X$ 中极限的唯一性逼出 $x_0=y_0\in Y$。最实用的推论是：**证一个 subspace（子空间）完备，只需证明它是某个完备大空间的闭子集**——例 13.63 用的正是 $C[a,b]$ 是完备 $M[a,b]$ 的闭 subspace（子空间）。这个「向下继承」与算法里「把新问题归约到已解决的母问题」同构：CLRS 讲 reduction（归约）时，正是先有母算法的保证，再只验证子条件成立即可；这里也只验「闭」这一条。但要提醒：闭性判据只在母空间完备时生效——$\mathbb{Q}\cap[0,1]$ 在 $\mathbb{Q}$ 中是 closed set（闭集），却因 $\mathbb{Q}$ 不完备而照样不完备。由此也能理解闭 subspace（子空间）（在完备大空间中即完备）与可分（separable，存在可数稠密子集）为何常在 metric space（度量空间）与泛函分析中成对出现：一个管「极限不逃逸」，一个管「用可数多元素逼近」。

---

<span style="color:#2471a3;font-weight:bold;">[theorem]</span> **定理 13.64**：设 $X$ 是 complete metric space（一个 complete metric space（完备度量空间）），并设 $Y$ 是 $X$ 的一个 subspace（子空间）。

**则 $Y$ 完备当且仅当 $Y$ 在 $X$ 中是闭的。**

<span style="color:#2471a3;font-weight:bold;">[proof]</span> **证明**：首先假设 $Y$ 是闭的，且 $\{y_k\}$ 是 $Y$ 中的一个 Cauchy 序列。

由于 $X$ 完备，$\{y_k\}$ 收敛到 $X$ 中的某个点 $x_0$。

但 $Y$ 是闭的，所以 $x_0 \in Y$。

于是 $Y$ 完备。

反过来，假设 $Y$ 完备。

我们证明 $Y$ 是闭的。

设 $x_0$ 是 $Y$ 的一个 limit point（聚点）。

则存在 $Y$ 中的序列 $\{y_k\}$ 使得 $y_k \to x_0$。

这个序列在 $X$ 中收敛，因而是 $X$ 中的 Cauchy 序列，从而也是 $Y$ 中的 Cauchy 序列。

由于 $Y$ 完备，序列 $\{y_k\}$ 收敛到 $Y$ 中的某个点 $y_0$。

但极限是唯一的，故 $y_0 = x_0$。

于是 $x_0 \in Y$，且 $Y$ 是闭的。$\square$

> <span style="color:#7f8c8d;">TBB §13.8, p.578</span>

### p578 §13.8.3 Cantor 交集性质（Cantor Intersection Property）

> <span style="color:#7f8c8d">*（本小节为 Enrichment section（拓展节），可略去。）*</span>

这里给出 completeness（完备性）的另一个判别准则。

你会认出，这个定理是 $\mathbb{R}$ 中那熟悉的 Cantor 交集定理（Cantor intersection theorem，见第 4.5.2 节）的直接推广。

<span style="color:#2471a3;font-weight:bold;">[theorem]</span> **定理 13.65**：一个 metric space（度量空间） $(X,d)$ 是完备的，当且仅当每个半径趋于 0 的 closed ball（闭球）递降序列之交恰由单个点构成。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 定理 13.65 把实数轴上的闭区间套直觉升级为一般 metric space（度量空间）版本：**$X$ 完备当且仅当对任一递降的非空 closed set（闭集）列 $F_1\supset F_2\supset\cdots$，只要 diameter（直径）$\operatorname{diam}(F_n)\to0$，交集就恰含一个点**。你在 TBB 第 4 章学过实数版 Cantor 交集定理（递降闭区间且长度趋于 $0$ 则交于一点），这里把「区间长度」换成「 diameter（直径）」、把「实数的 completeness（完备性）」换成「任意 metric space（度量空间）的 completeness（完备性）」。两个守恒条件缺一不可。若集合不闭：$I_n=(0,10^{-n})$ 递降且 diameter（直径）趋于 $0$，交集却是 empty set（空集），因为 limit point（极限点） $0$ 始终落在每个开区间之外。若 diameter（直径）不趋于 $0$：$\bigcap_n [n,\infty)=\varnothing$（闭但无界、 diameter（直径）恒为 $\infty$），或者 $F_n=[0,1+1/n]$ 交成整个 $[0,1]$——「恰一点」退化成「一坨」。反过来，若 $X$ 不完备，就有一条不收敛的 Cauchy 列，可用它造出 diameter（直径）趋于 $0$、交集为空的递降 closed set（闭集）族，所以这个性质与 completeness（完备性）等价。直观上， diameter（直径）趋于 $0$ 的递降 closed set（闭集）族像越箍越紧的铁环， completeness（完备性）保证这组铁环最终箍住且只箍住一个点；这与单调收敛定理同宗，都是用「单调收缩」逼出极限。它也直接为 contraction map（压缩映射）铺路：引理 13.73 与定理 13.75 的证明要构造一列递降 closed ball（闭球），其 diameter（直径）恰按 $\alpha^n$ 萎缩，正是本定理的用武之地。算法上的对应物是 CLRS 的 binary search（二分搜索）：区间逐轮减半、长度趋于 $0$，Cantor 交集性质保证唯一解被稳稳套住。

---

> <span style="color:#7f8c8d;">TBB §13.8, p.578</span>

我们把其证明留作习题 13.8.8（Exercise 13.8.8）。

另见习题 13.8.14，它表明对半径的要求不能去掉。

于是，当诸球的半径变小时，其交集由单个点构成。

但如果半径保持较大，那么交集不但不会变大，反而可能是空的！

你还应当检验下面这个有用的版本：



<!-- page 595: 书页 579, §13.8 Complete Spaces（完备空间） -->
> <span style="color:#7f8c8d;"> p 579 ｜ §13.8 Complete Spaces（完备空间）</span>

> <span style="color:#7f8c8d">书页 579 — §13.8 Complete Spaces（完备空间）（续）</span>


## p579 §13.8 完备空间（Complete Spaces）（续）

度量空间（metric space） $(X,d)$ 完备，当且仅当每一族**递减的 closed set（闭集）序列**（descending sequence of closed sets）——其中各 closed set（闭集）的**diameter**（直径）趋于零——之交恰好由一个点构成。


### p579 度量空间的完备化（Completion of a Metric Space）

> <span style="color:#7f8c8d" >*（拓展小节，可省略。）*</span>

在我们此前遇到的所有不 complete metric space（完备度量空间）例子中，我们其实都只是
在某个 complete metric space（完备度量空间）里挑了一个**非闭**（not closed）的子集。

采用这种方式，我们得到的那个子集里就会出现一些在本子集内不收敛的 Cauchy 序列。

例 13.61 与例 13.62 正是这种情形。

从某种意义上讲，可以证明这正是 Cauchy 序列不能收敛的 the only way（唯一途径）。

事实上总是这样：一个不完备空间必然"栖身"于某个更大的 complete metric space（完备度量空间）之内，
而前者中那些不收敛的 Cauchy 序列，势必会收敛到更大空间里的某一点。

更精确地说，若 $(X,d)$ 是一个 metric space（度量空间），则总存在一个 complete metric space（完备度量空间），
使得 $X$ 能够**等距嵌入**（isometrically embedded）到其中。

于是，存在一个 complete metric space（完备度量空间） $(Y,e)$ 及一个函数 $h: X \to Y$，
使得 $h$ 将 $X$ isometrically（等距地）映到 $h(X)$ 上。

此外，还可以做到让 $(h(X), e)$ 在 $(Y,e)$ 中**稠密**（dense）。

空间 $(Y,e)$ 被称为 $(X,d)$ 的**completion（完备化）**，且在等距意义下唯一。

它的含义是：若 $(Y',e')$ 是另一个使 $(X,d)$ 可以作为**稠密 subspace（子空间）**（dense subspace）嵌入其中的 complete metric space（完备度量空间），
则 $(Y',e')$ 与 $(Y,e)$ 是**等距的**（isometric）。

让我们将其正式陈述为一条定理，但并不在此给出证明。[^1]

<span style="color:#2471a3;font-weight:bold;">[theorem]</span> <span style="color:#c0392b;font-weight:bold;">定理 13.66</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> completion（完备化）是本章的「再造奇迹」，可概括成四步模板。(1) 取 $X$ 中全体 Cauchy 序列。(2) 把距离趋于 $0$ 的两条 Cauchy 序列视为等价：$(x_n)\sim(y_n)$ 当且仅当 $d(x_n,y_n)\to0$；这确是一个 equivalence relation（等价关系）。(3) 用等价类构成新空间 $\widehat X$，并定义 $\hat d([(x_n)],[(y_n)])=\lim_n d(x_n,y_n)$——需先证明该极限存在且与代表元选取无关，再验证 $\hat d$ 是度量。(4) 把每个 $x\in X$ 映到常数列 $(x,x,\dots)$ 代表的等价类，证明这是等距嵌入且像在 $\widehat X$ 中稠密。你立刻有两个现成案例：$\mathbb{R}=\overline{\mathbb{Q}}$——例 13.61 展示的正是 $\mathbb{Q}$ 中 Cauchy 列「无处落地」的困境，上述构造把洞补成实数；$C[a,b]=\overline{P[a,b]}$——例 13.62 的多项式列 uniform convergence（一致收敛）到 $e^t$ 却不在 $P[a,b]$ 中，Weierstrass 逼近定理再把所有连续函数补进 closure（闭包）（例 13.67）。第一性原理：完备化（completion）回答的问题是「该收敛却无处可去」的点值不值得收编；补齐前是不完备，补齐后得到唯一的最小完备扩张。这套 Cauchy 列构造与历史一脉相承：Cantor 1872 年用基本列定义实数，Dedekind 同年用 cut（分割）完成同一目标。与 CSAPP 的浮点可作对照：IEEE 754 只能表示实数的一个有洞的有限子集，舍入是把真值投回这个有洞子集，与 completion（完备化）把洞填上是方向相反的操作。唯一性定理则是定心丸：任何包含 $X$ 为稠密 subspace（子空间）的完备空间都与 $\widehat X$ isometry（等距同构），所以「最小」是本质的，不依赖具体构造。

---

设 $(X,d)$ 是一个 metric space（度量空间）。则存在一个 complete metric space（完备度量空间） $(Y,e)$ 与函数 $h: X \to Y$，
使得 $h$ 将 $X$ 等距映到 $h(X)$ 上，并具有下列性质：$(h(X), e)$ 在 $(Y,e)$ 中稠密。

具有这一性质的 $(Y,e)$ 在等距意义下唯一，并称为 $(X,d)$ 的**completion（完备化）**。

> <span style="color:#7f8c8d;">TBB §13.8, p.579</span>

显然，我们可以把实数空间 $\mathbb{R}$ 视作有理数空间 $\mathbb{Q}$ 的 completion（完备化）。

不过要注意，把 $\mathbb{Q}$ 作为稠密集嵌入到更大的 complete metric space（完备度量空间）中去，
这一目标可比定理表面所示要更加雄心勃勃：

因为其中还要求同时保留**代数结构与序结构**（algebraic and order structures），
而 $\mathbb{R}$ 的确做到了这一点。

<span style="color:#2471a3;font-weight:bold;">[example]</span> <span style="color:#c0392b;font-weight:bold;">例 13.67</span>

在例 13.62 中我们已证明多项式空间 $P[a,b]$ 是不完备的，
那么该用什么样的空间来充当它的 completion（完备化）呢？

魏尔斯特拉斯（Weierstrass）的一个定理[^2]表明，$P[a,b]$ 的 completion（完备化）正是 $C[a,b]$。

> <span style="color:#7f8c8d;">TBB §13.8, p.579</span>

[^1]: 习题 13.15.16 可作为一条证明的基础；另一种利用 Cauchy 序列的方法见 Bruckner, Bruckner, &amp; Thomson, *Real Analysis*, Prentice Hall (1997), §9.6.7。

[^2]: 参见第 10.8.4 节内容；另一不同证明见 Bruckner, Bruckner, &amp; Thomson, op. cit., §9.13。

> <span style="color:#7f8c8d">*（本页其余部分为 §13.8 节 Exercises（习题）区，按约定跳过。）*</span>

<!-- page 596: 书页 580, §13.8 Complete Spaces（完备空间）, Problems -->
> <span style="color:#7f8c8d;"> p 580 ｜ §13.8 Complete Spaces（完备空间）, Problems</span>

> <span style="color:#7f8c8d">书页 580 — 全页为 §13.8 Exercises（习题 13.8.2–13.8.13）区</span>

> <span style="color:#7f8c8d">*（本页全部为 §13.8 节习题区，含习题 13.8.2–13.8.13，按约定跳过。）*</span>



<!-- page 597: 书页 581, §13.9 Contraction Maps（压缩映射） -->
> <span style="color:#7f8c8d;"> p 581 ｜ §13.9 Contraction Maps（压缩映射）</span>

> <span style="color:#7f8c8d">书页 581 …</span>

> <span style="color:#7f8c8d">*（本页开篇仍为 §13.8 习题区，含习题 13.8.14–13.8.18，按约定跳过。）*</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 例 13.68 的 $f(x)=x+1$ 轻巧地戳破幻想：把 $\mathbb{R}$ 连续地映到自身，也可以没有任何 fixed point（不动点）——原因正是 $\mathbb{R}$ 无界，整体平移可以无限逃逸。这说明 fixed point（不动点）存在性需要更强的舞台：紧致（Brouwer 路线）或完备加压缩（Banach 路线）。Brouwer fixed point（不动点）定理（L. E. J. Brouwer，1881–1966，定理发表于 1911 年前后）说的是：$\mathbb{R}^n$ 中**紧凸集**（典型如 closed ball（闭球））到自身的连续映射必有 fixed point（不动点）。注意条件一个都不能省：紧致之外还需凸性——把圆环旋转一个非零角度，是紧集到自身的连续双射却无 fixed point（不动点）；凸性之外也需紧致——$x\mapsto x+1$ 映凸集 $\mathbb{R}$ 到自身却无 fixed point（不动点）。你早在 $[a,b]$ 上用 intermediate value theorem（中间值定理）（第 5 章）证过 $n=1$ 情形：若 $f:[a,b]\to[a,b]$ 连续，则 $g(t)=f(t)-t$ 在端点满足 $g(a)\ge0$、$g(b)\le0$，连续性逼它必过零，即 $f$ 有 fixed point（不动点）；Brouwer 正是这一维结论的高维推广。对比之下，Banach 压缩 fixed point（不动点）定理走另一条路：用强于连续性的距离收缩迫使迭代几何收敛到唯一 fixed point（不动点），且不要求紧致——例如 $x\mapsto x/2$ 在无界的 $\mathbb{R}$ 上是压缩（$\alpha=1/2$），照样有唯一 fixed point（不动点） $0$。换句话说，Brouwer 问的是「空间形状够不够好」，Banach 问的是「映射收缩够不够狠」。把两者并排是学本节的最佳姿势：**紧致给存在性（未必唯一），完备+压缩给存在且唯一的构造性算法**，这正是定理 13.75 的战略位置。

---


## p581 §13.9 压缩映射 Contraction Maps

设 $f$ 为把区间 $[a,b]$ 映到自身的 continuous function（连续函数）。
则 $f$ 必有一个 fixed point（不动点）；也就是说，存在点 $x \in [a,b]$ 使得 $f(x) = x$。

为看清这一点，注意若 $a$ 与 $b$ 均非 fixed point（不动点），则 $f(a) > a$ 且 $f(b) < b$。

函数 $g(t) = f(t) - t$ 满足 $g(a) > 0 > g(b)$。

由于 $g$ 连续，可应用 intermediate value theorem（中间值定理）证得存在一点 $x$ 使 $g(x) = 0$（定理 5.53）。

由此即得 $f(x) = x$。

对于把 $\mathbb{R}$ 映到 $\mathbb{R}$ 的连续函数，对应的结论则未必成立。

<span style="color:#2471a3;font-weight:bold;">[example]</span>

<span style="color:#c0392b;font-weight:bold;">例 13.68</span>

函数 $f(x) = x + 1$ 把 $\mathbb{R}$ 映到自身，却没有任何 fixed point（不动点），因为对任何 $x$ 值 $f(x) = x$ 均不成立。

> <span style="color:#7f8c8d;">TBB §13.9, p.581</span>

> <span style="color:#7f8c8d">*（此例说明：把 $\mathbb{R}$ 映到自身的连续函数完全可能没有不动点，这正是把目光转向完备度量空间的动机。）*</span>

> <span style="color:#7f8c8d">*（本页之后为 §13.9 正文首段承上启下，接书页 582 继续讨论。）*</span>

<!-- page 598: 书页 582, §13.9 Contraction Maps（压缩映射） -->
> <span style="color:#7f8c8d;"> p 582 ｜ §13.9 Contraction Maps（压缩映射）</span>

> <span style="color:#7f8c8d">书页 582 …</span>


## p582 §13.9 压缩映射（续）

映射 fixed point（不动点）的存在性在分析学中已被证明具有相当的重要性。

我们会问：究竟需要空间 $X$ 具备怎样的性质，才能保证每一个连续函数 $f : X \to X$ 都有 fixed point（不动点）。

例如，Luitzen Brouwer（1881–1966）的一个著名定理断言：$\mathbb{R}^n$ 中的任何 closed sphere（闭球）都具有这一性质。

我们转而把注意力加以限制：并不考虑一切连续函数，而只考虑在将要定义的意义下为 contraction（压缩映射）的那些函数。

例如，若函数 $f : \mathbb{R} \to \mathbb{R}$ 满足 Lipschitz condition（利普希茨条件）
```math
|f(x) - f(y)| \le \alpha |x - y|
```
对一切 $x, y \in \mathbb{R}$ 成立，其中 $0 < \alpha < 1$，则 $f$ 就是"压缩"的，其含义是：任意两点 $x$ 与 $y$ 被映到更靠近一起的点 $f(x)$ 与 $f(y)$。

这一条件足以保证 $f$ 必有一个 fixed point（不动点）。

<span style="color:#2471a3;font-weight:bold;">[example]</span>

<span style="color:#c0392b;font-weight:bold;">例 13.69</span>

函数 $f(x) = x/2$ 或 $g(x) = \sin(x/2)$ 都把 $\mathbb{R}$ 映到 $\mathbb{R}$，并且二者都满足 $\alpha = 1/2$ 的上述 Lipschitz 条件。
> <span style="color:#7f8c8d">*（只需检验其导数并应用 mean value theorem（均值定理）。）*</span>

此时 $f$ 与 $g$ 的 fixed point（不动点）很容易求出：只要看 $f$（或 $g$）的图像与直线 $y = x$ 的交点即可。

> <span style="color:#7f8c8d">*（例如 $f(x)=x/2$ 与 $y=x$ 交于 $x=0$，故不动点为 $0$。）*</span>

> <span style="color:#7f8c8d;">TBB §13.9, p.582</span>

关于某些 Lipschitz 函数 fixed point（不动点）存在性的这一陈述，是 complete metric space（完备度量空间）一个重要性质的特殊情形。

这一性质通常称为 Banach's fixed point theorem（巴拿赫 fixed point（不动点）定理），它断言：完备度量空间（complete metric space）到自身的每一个 contraction map（压缩映射）都有唯一的 fixed point（不动点）。

让我们给出这些术语的精确定义。

<span style="color:#2471a3;font-weight:bold;">[definition]</span>

<span style="color:#c0392b;font-weight:bold;">定义 13.70（contraction map（压缩映射） contraction map）</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> contraction（压缩映射）定义里最重要的红线是**严格且统一**：$d(A(x),A(y))\le\alpha\,d(x,y)$ 中的 $\alpha$ 必须是同一个、贯穿全程小于 $1$ 的常数；只是「每对点都靠近一点」（$d(A(x),A(y))\lt d(x,y)$ 对一切 $x\ne y$ 成立）不够。例 13.74 的 $f(x)=x+1/x$ 马上演示这种「看上去收缩」的映射如何没有 fixed point（不动点）。第一性原理追问：为什么必须统一 $\alpha<1$？因为 fixed point（不动点）的证据链是 $d(A^n(x),p)\le\alpha^n d(x,p)$；若只有逐点严格收缩，比值 $d(A(x),A(y))/d(x,y)$ 的上确界可能等于 $1$，$\alpha^n$ 就不会按几何级数归零，误差失去统一的衰减速率。形象地说，逐点收缩保证「每走一步都更近」，但不保证「每步至少按某个固定比例靠近」；只有后一条才能把无穷多步的累计误差压成几何级数。这与数值分析里 fixed point（不动点）迭代的收敛条件同源：把第 $n$ 步的距离看成残差，$\alpha$ 就是残差衰减因子，$\alpha<1$ 保证残差按 $\sum_{n\ge0}\alpha^n=1/(1-\alpha)$ 的节奏被控制；工程上「局部表现好但全局衰减因子逼近 $1$」正是迭代慢得不可用的根源。另有一条检验捷径（例 13.69）：当 $A$ 在区间上可微且 $|A'(x)|\le\alpha<1$ 处处成立时，由第 5 章的 mean value theorem（均值定理），$|A(x)-A(y)|=|A'(c)|\,|x-y|\le\alpha|x-y|$，立得压缩性——这是你用导数控制函数增量的老经验在压缩语言下的直接移植。

---

设 $(X, d)$ 为 metric space（度量空间），且设 $A : X \to X$。
若存在数 $\alpha \in (0, 1)$ 使得
```math
d\big(A(x),\, A(y)\big) \le \alpha\, d(x,y)
```
对一切 $x, y \in X$ 成立，则称 $A$ 为 contraction map（压缩映射）。

> <span style="color:#7f8c8d;">TBB §13.9, p.582</span>

<span style="color:#2471a3;font-weight:bold;">[definition]</span>

<span style="color:#c0392b;font-weight:bold;">定义 13.71（fixed point（不动点） fixed point）</span>

设 $(X, d)$ 为 metric space（度量空间），且设 $A : X \to X$。
满足 $A(x) = x$ 的点 $x \in X$ 称为 fixed point（不动点）。

> <span style="color:#7f8c8d;">TBB §13.9, p.582</span>

属于 contraction map（压缩映射）的若干直接性质需要我们加以确立。
第一条表明：若一个 contraction map（压缩映射）有 fixed point（不动点），则它至多只有一个 fixed point（不动点）。

<span style="color:#2471a3;font-weight:bold;">[lemma]</span>

<span style="color:#c0392b;font-weight:bold;">引理 13.72</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 引理 13.72 与 13.73 合起来装配了压缩迭代的「收敛— fixed point（不动点）」双向引擎，且这两步都不需要 completeness（完备性）。引理 13.72 的唯一性证明清新明洁：设 $x,y$ 都是 fixed point（不动点），代入压缩不等式得 $d(x,y)=d(A(x),A(y))\le\alpha\,d(x,y)$；因 $\alpha<1$，唯一能喂饱这个不等式的是 $d(x,y)=0$，即 $x=y$。这个「把同一个量反向套在自身上、逼它等于 $0$」的手法，是唯一性证明里的常客。引理 13.73 讨论迭代序列 $x_0, A(x_0), A^2(x_0),\dots$ 的两个方向：(1) 若 fixed point（不动点）存在，则迭代必收敛到它，因为 $d(A^n(x_0),p)\le\alpha^n d(x_0,p)\to0$；(2) 若迭代收敛到某点 $y$，则 $y$ 必是 fixed point（不动点）——由 $A$ 的连续性（contraction map（压缩映射）是 Lipschitz 的），$A(y)=A(\lim_n A^n(x_0))=\lim_n A^{n+1}(x_0)=y$。证明的技术核心是把压缩不等式反复复合，得到 $d(A^n(s),A^n(t))\le\alpha^n d(s,t)$：收缩逐层叠加成几何衰减。这正是 CLRS 递归分析里「每层把规模缩 $\alpha$ 倍、总工作量 $\sum\alpha^n$ 可求和」的思想；相邻迭代点的距离 $d(A^n(x_0),A^{n+1}(x_0))\le\alpha^n d(x_0,A(x_0))$ 也是几何级数，收敛的本源就在这里。要强调的是，这两个引理只谈「若 fixed point（不动点）存在」与「若迭代收敛」两条条件结论，尚未保证任何一条前提成立；把存在性这缺掉的一环补上，要等定理 13.75 动用 completeness（完备性）。顺序记牢：**先唯一性，再收敛性，最后 completeness（完备性），三层各司其职**。

---

设 $A$ 是有一个 fixed point（不动点）的 contraction map（压缩映射）。
则那个 fixed point（不动点）是唯一的。

<span style="color:#2471a3;font-weight:bold;">[proof]</span>

<span style="color:#c0392b;font-weight:bold;">证明</span>

为证明同一收缩映射不可能有两个 fixed point（不动点），注意若 $A(x) = x$ 且 $A(y) = y$，则
```math
d(x, y) = d\big(A(x), A(y)\big) \le \alpha\, d(x, y).
```
由于 $\alpha < 1$，这蕴含 $d(x, y) = 0$，从而 $x = y$。

$\square$

> <span style="color:#7f8c8d;">TBB §13.9, p.582</span>

压缩与 fixed point（不动点）之间关系的另一特征在于：若 $A$ 是 contraction map（压缩映射），则 sequence of iterates（迭代序列）
```math
x_0,\; A(x_0),\; A\big(A(x_0)\big),\; A\Big(A\big(A(x_0)\big)\Big),\; \dots
```
要么必然收敛到 fixed point（不动点），要么（若不存在 fixed point（不动点））必然发散。

> <span style="color:#7f8c8d">*（本页到 §13.9 迭代序列之观察为止，下一段将由此引入压缩映射的收敛性质。）*</span>



<!-- page 599: 书页 583, §13.9 Contraction Maps（压缩映射） -->
> <span style="color:#7f8c8d;"> p 583 ｜ §13.9 Contraction Maps（压缩映射）</span>

> <span style="color:#7f8c8d">书页 583 · §13.9 Contraction Maps（压缩映射）</span>

## p583 §13.9 压缩映射（Contraction Maps）（续）

<span style="color:#2471a3;font-weight:bold;">[lemma]</span> **引理 13.73**：设 $A$ 是一个 contraction map（压缩映射） contraction map，令 $x_0$ 是（某个） metric space（度量空间）中的元素，并构造序列

```math
x_1 = A(x_0),\quad x_2 = A(x_1),\quad x_3 = A(x_2),\ \ldots
```

那么

1. 若 $A$ 有 fixed point（不动点） fixed point $x$，则 $x_n \to x$。
2. 若 $x_n \to x$，则 $x$ 是 $A$ 的 fixed point（不动点）。

<span style="color:#2471a3;font-weight:bold;">[proof]</span> **证明**：设 $s, t$ 是 metric space（度量空间）中的任意两个元素，并令 $A^n$ 表示 $A$ 与其自身的 $n$ 次复合 composition。注意到，由 contraction map（压缩映射）的定义，

```math
d(A(s), A(t)) \le \alpha\, d(s, t),
```

以及

```math
d(A^2(s), A^2(t)) \le \alpha\, d(A(s), A(t)) \le \alpha^2\, d(s, t),
```

如此这般继续下去，便得到

```math
d(A^n(s), A^n(t)) \le \alpha^n\, d(s, t) \tag{9}
```

对所有 $n$ 成立。将 $s$ 换成 $x_0$，将 $t$ 换成 $x$，其中 $x$ 是 $A$ 的 fixed point（不动点），故而 $x = A(x) = A^2(x) = \cdots = A^n(x)$，于是得到

```math
d(A^n(x_0), x) \le \alpha^n\, d(x_0, x) \to 0 \tag{10}
```

当 $n \to \infty$ 时成立。这证明了第一个断言。

为证第二个断言，我们先来验证每个 contraction map（压缩映射）都是连续的（见习题 13.9.5）。设 $x_n \to x$。注意 $x_{n+1} = A(x_n)$ 且 $x_{n+1} \to x$；由连续性，$A(x_n) \to A(x)$，因此 $A(x) = x$，即 $x$ 是 $A$ 的 fixed point（不动点）。$\square$

> <span style="color:#7f8c8d;">TBB §13.9, p.583</span>

这两个引理并未确立一个 contraction map（压缩映射） fixed point（不动点）的存在性；事实上，很容易举出一个没有 fixed point（不动点）的 contraction map（压缩映射）的例子。我们将看到，完备空间 complete space 上的 contraction map（压缩映射）必有一个 fixed point（不动点）。但请注意，一个 contraction map（压缩映射）所做到的并不仅仅是"把点彼此拉得更近"：它把它们以一个严格小于 1 的因子 factor 拉到一起。下面的例子展示了一个（在完备空间上）近乎压缩的映射，却没有任何 fixed point（不动点）。

<span style="color:#2471a3;font-weight:bold;">[example]</span> **例 13.74**：函数

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> 例 13.74 是区分「逐点严格收缩」与「统一 $\alpha<1$」的分水岭，反复体会能避免概念误判。函数 $f(x)=x+1/x$ 在 $[1,\infty)$ 上满足 $|f'(x)|=|1-1/x^2|<1$，且 $x\ne x+1/x$ 故无 fixed point（不动点），看似压缩实则不是。由 mean value theorem（均值定理），任取 $x\lt y$ 都有 $|f(x)-f(y)|=|f'(c)|\,|x-y|<|x-y|$，逐点看确实「每对点都被拉近」；但压缩定义要求的是 $\sup_{x\ne y}\frac{|f(x)-f(y)|}{|x-y|}\le\alpha<1$，而这个上确界在 $[1,\infty)$ 上等于 $1$——因为 $x\to\infty$ 时 $f'(x)\to1$，不存在任何低于 $1$ 的常数 $\alpha$ 能统一压住所有点对的收缩率。图 13.4 的标注 $A/B\to1$ 点破的正是这一点：当 $x_1,x_2\to\infty$ 时，两像点距离与原像点距离之比趋于 $1$。第一性原理：压缩关心的不是在某个有限区域里缩得多狠，而是最坏处（这里是无穷远）的收缩率是否被钉死在 $<1$。这个训诫在工程上同样成立：数值迭代若只是局部表现好、全局衰减因子逼近 $1$，残差可能收敛极慢甚至停滞。最后对比两种 fixed point（不动点）配方：Brouwer 型（紧致）给存在性但不给唯一性，也未必可构造；Banach 型（完备+统一压缩）给出可构造、可估计误差且收敛到唯一 fixed point（不动点）的迭代。Wikipedia 的 Contraction mapping 词条也以 $[1,\infty)$ 上的 $x+1/x$ 为经典反例。

---

```math
f(x) = x + 1/x
```

把 complete metric space（完备度量空间） $[2, \infty)$ 映到自身，并且 $f'(x) = 1 - x^{-2}$ 满足 $0 < |f'(x)| < 1$ 对所有 $x \in [2, \infty)$ 成立。因此，若 $x$ 与 $y$ 彼此靠近，则 $f(x)$ 与 $f(y)$ 甚至更靠近。但这个函数没有 fixed point（不动点），因为对所有 $x$，

```math
x \ne x + 1/x.
```

请注意，它却并非一个 contraction map（压缩映射）。不等式

```math
|x + 1/x - (y + 1/y)| \le \alpha\, |x - y|
```

不可能对所有 $x, y \in [2, \infty)$ 和任何 $\alpha < 1$ 都成立（尽管它确实对 $\alpha = 1$ 成立）。[参见图 13.4。注意 $A/B < 1$，但 $\lim_{x_1,\,x_2 \to \infty} A/B = 1$，这正说明函数 $f$ 在 $[2, \infty)$ 上不可能是 contraction map（压缩映射）。] $\square$

> <span style="color:#7f8c8d;">TBB §13.9, p.583</span>

---

<!-- page 600: 书页 584, §13.9 Contraction Maps（压缩映射） -->
> <span style="color:#7f8c8d;"> p 584 ｜ §13.9 Contraction Maps（压缩映射）</span>

> <span style="color:#7f8c8d">书页 584 · §13.9 Contraction Maps（压缩映射）</span>

<span style="color:#2471a3;font-weight:bold;">[figure]</span> **图 13.4**：函数 $f(x) = x + 1/x$ 与 $g(x) = x$ 的图像，其中 $A = d(f(x_1), f(x_2))$，$B = d(g(x_1), g(x_2))$。

![图 13.4](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAABjAAAALRCAIAAAB6Un2dAAAACXBIWXMAAC4jAAAuIwF4pT92AABxfUlEQVR4nOzdCVyUdf7AcaFQy8zUyv5uNYYoHniEZ5mKqJlGiGZqppUamrmmpnmguZlra5ZamiiXeB+R5ZWJB5IOIGoe5UWhpigaIggIco7/3/rszhLgMOAzz/PMw+f9mte+ZJ5nnt9XeXh257PDTKXbAAAAAAAAgIIqqT0AAAAAAAAAKhaCFAAAAAAAABRFkAIAAAAAAICiCFIAAAAAAABQFEEKAAAAAAAAiiJIAQAAAAAAQFEEKQAAAAAAACiKIAUAAAAAAABFEaQAAAAAAACgKIIUAAAAAAAAFEWQAgAAAAAAgKIIUgAAAAAAAFAUQQoAAAAAAACKIkgBAAAAAABAUQQpAAAAAAAAKIogBQAAAAAAAEURpAAAAAAAAKAoghQAAAAAAAAURZACAAAAAACAoghSAAAAAAAAUBRBCgAAAAAAAIoiSAEAAAAAAEBRBCkAAAAAAAAoiiAFAAAAAAAARRGkAAAAAAAAoCiCFAAAAAAAABRFkAIAAAAAAICiCFIAAAAAAABQFEEKAAAAAAAAiiJIAQAAAAAAQFEEKQAAAAAAACiKIAUAAAAAAABFEaQAAAAAAACgKIIUAAAAAAAAFEWQAgAAAAAAgKIIUgAAAAAAAFAUQQoAAAAAAACKIkgBAAAAAABAUQQpAAAAAAAAKIogBQAAAAAAAEURpAAAAAAAAKAoghQAAAAAAAAURZACAAAAAACAoghSAAAAAAAAUBRBCgAAAAAAAIoiSAEAAAAAAEBRBCkAAADYk7gzZ/ymTr3bbfasWQFLl27etCklJUXtSQEAwF0RpAAAAGBnMjIyoozGDu3bOxsM0q31s89+PGPG/HnzJn/44Ytdu4p7XF1cRo0ceSkhQe1hAQBACQhSAAAAsEsfz5hhDlKbN20y319QULDE31+6v1OHDomJiSoOCQAASkSQAgAAgF3yHT5cqk4N69fPyMgosvW1V1+Vtg547TVVxgMAABYQpAAAAGCXXnj+eSk5Dezfv/jWzz/7zPz6qWtJScqPBwAALCBIAQAAwP4kJCSYe9MSf//iOwQHBZl3OH7smPITAgAACwhSAAAAsD9rV68296YTJ04U32Hmxx+bd0hOTlZ+QgAAYAFBCgAAAPZnpK+vFJvatGplMpmK79DrpZekHbp26aL8eAAAwDKCFAAAAOxMXl5e86ZNpd40Yfz44jvs+PFHaWsDZ+f9+/YpPyEAALCMIAUAAAA7czA21vzreJs3bSqy9cft25u4uopNLZs12/T996pMCAAALCNIAQAAwM58MXeuOUgdPXLk3NmzcXFx23/44Z+ffPJKr17izi6dOs2dM+fGjRtqTwoAAEpGkAIAAICd8fbyMgep4rcZ06dnZWWpPSPKLywsrH79+jt27FB7EACADRGkAAAAYE+uX79ev149qT0tmD8/IyMjOTn53Nmzu3ftenfECOn+9m3a7PvpJ7UnRXmEhoY6OjpWqlTpe37dEgB0jSAFAAAAe7Jl82bzi6EOHz5cZOuUSZPMW/dGRKgyIcpt4cKFle6YOXOm2rMAAGyLIAUAAAB7MvGDD6Te1Lxp07y8vCJbCwoKunTqJO3Q2t09MzNTlSFRDv/85z+lGrVgwQK1ZwEA2BxBCgCgCTt27KhZs2ZMTIzagwDQunatW0u9aaSvb4k7zJ41638voTp0SOHxUA4mk+nDDz+sVKmSo6NjcHCw2uMAAJRAkAIAaMK7774rnor861//UnsQAJp2+tQpc2xau3p1ifsELF1q3mflihUKT4iyys/PHzFihPivACcnp/Xr16s9DgBAIQQpAIAmEKQAWKNwbLp48WKJ+0z38zPvs37dOoUnRJnk5uYOHDhQXP+rVq26bds2tccBACiHIAUA0ASCFABrvPH661Jp6tKp0932eX3AAH5lzy7cunXLy8tLXPwfeuihvXv3qj0OAEBRBCkAgCYQpACUKisrq1GDBlJpmubnV+I+v//+u6uLi7SPp4eHyWRSeEhYKSMjo0uXLuLKX7NmzdjYWLXHAQAojSAFANAEghSAUkXs2WN+6dO2rVtL3Gdg//7SDvXr1dv3008KTwgrpaSktGvXTlz2H3/88ePHj6s9DgBABQQpAIAmEKQAlGrC+PHmIFX8Qzlv3rz5wbhx0lZXF5ewb75RZUiU6sqVK82aNRPX/KeeeurMmTNqjwMAUAdBCgCgCQQpAJYdPXLE/Pt64vb6gAHG/fsTExN///33vRERs2fNerZ5c3F/w/r1x/z97ydOnFB7XpTsjz/+cHFxERd88Z/iz2qPAwBQDUEKAKAJBCkAdxMXFzewf//69eqZa1SR27PNm7/Sq9e7I0YsWrjwzz//VHte3NWZM2eeeuopcbV3c3O7cuWK2uMAANREkAIAaAJBCgD07dixY48//ri41Ldp0+b69etqjwMAUBlBCgCgCQQpANCxmJiYRx55RFznO3funJ6ervY4AAD1EaQAAJpAkAIAvdq1a1e1atXERb5Xr15ZWVlqjwMA0ASCFABAEwhSAKBLmzZtqly5srjC9+/fPycnR+1xAABaQZACAGgCQQoA9Gf16tX33XefuLwPGzYsPz9f7XEAABpCkAIAHTpz+vTaNWuWhYRER0UV36rk/0Etnn5kZGRYsydBCgB0ZsmSJQ4ODuLaPnbsWJPJpPY4AABtIUgBgK6kp6e/9+67HZ57bvmyZZ/NmeNsMPgOH174aUB6WtrgQYN+++03ZeZJSEh4Z9gwa/YkSAGAnnz22WeV7pg5c6baswAAtIggBQD6kZmZ6f3yy63d3a9evSq+XB4a6mwwiFvsgQPSDteSkrx69ty6ZYuSU70+YMDRI0dK3Y0gBQC6MXXqVKlGLViwQO1ZAAAaRZACAP2YOnmys8HwbViY9OX2H34QXzZ3c0tJSRFfpqam9ujWbe6cOQpPFbBkyZuDB5e6G0EKAHTAZDKNGjVKXM8dHR1DQ0PVHgcAoF0EKQDQibi4OGeDoV3r1rm5ueY7fzl+PD0t7fadF0/16d27X9++yr+n7PFjx8Rg8fHxlncjSAGAvRP/FTN48GBxMXdycgr77/87AgBAiQhSAKAT48eOdTYY/KZOLXHruyNG1K9X7+TJkwpPJeTm5ro888yir76yvBtBCgDsWk5Ojo+Pj7iSP/DAA+Hh4WqPAwDQOoIUAOhBQkJCA2dnZ4Nh186dxbcGBQb+u1VNmaL8YBKPjh179uhheR+CFADYr8zMzO7du4vLeI0aNfbv36/2OAAAO0CQAgA9WPTVV84GQwNnZ/GUoMimM6dPi/vF7fKlS6rMJrz95ptivISEBAv7EKQAwE6lpqZ26NBBXMMfe+yxI1Z8igUAALcJUgCgDz179HA2GHq99FKR+00mU7++fcWm0aNGqTKYZOyYMWKG8B07LOxDkAIAe/Tnn3+2bNlSXMCffPLJ06dPqz0OAMBuEKQAwF7FxMQs8fcXt/nz5jkbDOLWo3t36R5xO3z4sNhn65Yt0qafIiPvdpzs7Ozw8HC/KVPEw9u0avXj9u2Ft+7auXNg//4vvfjiL8ePl3tUv6lTxQxfWfzwb4IUANidhIQEV1dXcfV2cXH5448/1B4HAGBPCFIAYK8CAwJGvPOOuHl6eEjVydvLS7pH3KKjosQ+L/fsKe53b9Hibh+ud+PGjUkTJwYsWfLBuHHSQbp07mzeusTfX7pT3D6ZObPco4rHiiOMGjnSwj4EKQCwL/Hx8QaDQVy6mzVrduXKFRmPHBsbO378+KNHj8p4TACA1hCkAMDujRk9WmpGRT5ELzo6Wrp//Nix1hxH+r0/cTt//rz4cvOmTa+9+uqpkydXr1rlN2WKdGf5iIeLw77q42NhH4IUANiREydOPPHEE+K63a5du5SUFBmPHBMT4+Pj4+XlFRERIeNhAQBaQ5ACALvX+YUXnA0Gt8aNi7wMapqfnxSYtm7ZYs1xFn75pbT/9999dzY+vmuXLpafY4h9Yg8cSEtLK/XI495/Xxz2xa5dLexDkAIAe3Ho0KFatWqJi7anp2dGRoaMRzbXKH9/f5PJJOORAQBaQ5ACAPuWkpIiVaRBAwcW2dS+TRtpk5X/3/WBmBhp/xnTp/fr00d6F6oSxR440M3T0/zbfGPHjCn+6X6FvTl4sNjt+XbtLOxDkAIAu7B3796HHnpIXLG9vb2zs7NlPDI1CgAqFIIUANi3yMhIqQrN+/zzwvcnJiZK93fq0MHKQ4nnFY0aNhQPcXVx+XjGjLvtFvbNN61atpwwfvznn302aOBAaZUxo0dbOLL0LlfiURb2IUgBgPZt2bKlatWq4nL9xhtv5OXlyXjk6OhoahQAVCgEKQCwb+bfs9u7d2/h+yP27JHuHz1qlPVH69+vn+UXVV2+fLlfnz5JSUnmewIDAqSHnDt7tsSHiOcVUucq/HbpxRGkAEDjVq9eff/994tr9XvvvSdvMzLXqCVLllCjAKCCIEgBgH0bPnSo1INu3LhR+P51a9dK9y/++mvrj/bF3LnSo+LOnClxh107d15KSCh8j3jm0LFDB/GQbVu3lviQ8+fPS8cs/Kbmu3btkt5/xLInnnjCwm8OAlpm5UleXO3atfft21emtS5cuNCoUaNyrOXk5PR1WS4REh8fn3KsJQwZMqSsa82dO9fR0bEca7Vs2bLIVbFU5f6WPfroo2W9Ut3Ltyw0NLRMawkvvvhiOdaq9Ndvmb+/v4ODg7hz2rRpZR3AsqioKGoUAFRABCkAsG9tWrVyNhi6e3oWud/8wiUr39FcMn/ePOlR69autf5Rbw0Z8u+XaN3l45DEANIxJ02caL4zLCxMPK0q9blQ1apVIyMjrZ8E0A4rT/LixKO2bdtWprXi4uJq165djrWEjz76qKx/tTZt2pRvrS5dupR1rfHjx5dvrSeeeCI5OblMa5X7W1a5cuWyXqnu5Vv2+V9/QdsajRs3Lt9a5m/Z7NmzpXu++OKLsq5umdFolGrU0qVLqVEAUKEQpADAjl2+dElqPZM//LDIpkULF0qbjh09auXR4s6ckfKWuE2cMMHKR4nnDx3at3dv0SIrK6vEHWbPmiUdc+2aNYXvv3nzZkohQ4cOFU91ZsyYUfhOy++VDmhckZPcSuJR5VgrOzu7HGuV9TVEkvz8/HKsJRQUFJRjudTU1HKslZOTU461+JYVIb5l4iI/YcIEcX12dHQMDg4ux+oWGI3G3r17U6MAoGIiSAGAHftx+3ap9XyzYUORTQFLlkibEhMTrTmUePL2cs+eEXv2SG9A7tGxo5Uz7PjxR7H/t2Fhd9vBx9tbmuT8uXMWjsN7SAGA1uTn57/zzjuV7rxwL+zu1/nyoUYBQAVHkAIAO/avTz+VWk98fHyRTWvXrJE2paenW3Oo2bNmiaOJP/hNnSo98OrVq6U+Shz8ubZtp/n53W2H5OTk+vXqiaP1fuUVy4ciSAGApuTk5Lz22mviyvzAAw+Eh4fLe3BzjQoICKBGAUDFRJACADs2aMAAZ4Ph2ebNi/+v+cjISKkr5ebmlnqcvRER/fv1kz7A2/yWT+Y3n1q/bl2J7w8lFh3p6ztm9GgLv4bz3caN0tFWrlhheQaCFABoR2ZmZo8ePcRluUaNGlFRUfIe3Gg0ent7e3l5BQYGUqMAoMIiSAGAvSooKGjetKmzweA7fHjxrfHx8VIJys7OLr5VPAGIjoqSXld15vTpnj16XEtKkjaJP0gP/Pt774kvD8bGlnh84V+zZ4tNloPXuyNGiEO1bd361q1blv86BCkA0IjU1NQOHTqIa/Ljjz9+7NgxeQ++f/9+ahQA4DZBCgDs1++//y6Vo1UrVxbfmp2d7eri8u9f2UtLK771h23bpMe+2LVr29atT548WXirV8+e0tYR77zTtUuX5GvXih8hKDCw1Bp19erVBs7O4jjLQkJK/esQpABAC8Slu2XLluKC/PTTT//222/yHrxwjZL3yAAAu0OQAgB79W1YmJSNLly4UOIO0i/0nT9/vvim48eOSY9t4upa/NPKv9mwQdr6fLt2cXFxxR++ft26Ee+8U+ovAy6YP18cpK+Pj/TLgJYRpABAdX/88UfDhg3F1djV1fXixYvyHtxco4KCguQ9MgDAHhGkAMBezZg+3dlg8PTwuNsOS/39xQ6HDh4scWtCQsKOH3+82zuXR0dHb9u6NSsrq/imH7ZtG+nrW7hGmUym4lFMPLZd69bN3dzEQqX/ZQhSAKC2M2fOPPXUU+JS/Oyzzyb99/e45bJv3z5qFACgMIIUANgr6Rfrgu7+Ww8nT54UO6xetUrGRSMjI997990iNWrRV1/t3bu3yJ7zPv9crL5t61Yrj0yQAgAVHTly5LHHHhPX4Y4dO6aV9Lve94IaBQAojiAFAHYpNTXV5Zln3Bo3LvEtoiQmk6nzCy9MmTRJrkUPHTzYxNW1S6dOPbp1k24vdu3q3qJF+zZt8vPzC+958eLFRg0blmlpghR0Jjs7e/fu3RY+gxLQjn379j388MPiItyrV6/MzEzZDy7VqODgYHmPDACwawQpALAPaWlp6enp5i/Xr1vnbDB8PGOG5UcFBgR09/SUZYDLly83d3OT3luqyO2zOXMK75mTk+Pj7f3uiBHiD9YfnyAFnZk3b544pTdu3Kj2IEApfvjhhwceeECcrgMHDizTddsa5hoVYsWnWwAAKhSCFADYgcTERLfGjRs1bPjL8eO377z0ycfbu1XLltdKe4+PtLS05m5u8fHxioz5H35Tp34wblyR10yViiAFnZFOaX9/f7UHASxZu3atk5OTOFdHjhxZ1ut2qahRAAALCFIAYAcOHzokvRbpx+3bxZdrV69uWL/+3ogIax7rv3jx14sW2XjA/1n01VfT/fxMJlNZH0iQgs4QpKB9S5YscXR0FCfqlClTynHdtsz8mXrUKABAiQhSAGAHCgoKBrz2mrPB8PWiRQu//NKjY8fibyJ+N7du3doZHm7L6f7iYGxs+R5IkILOEKSgcbNnz650x9y5c2U/uLlGLVu2TPaDAwD0gSAFAPYhNzc3PDw8OCho186dWVlZao8jP4IUdIYgBc0ymUwTJkwQ56ejo6MtPvaOGgUAsAZBCgCgCQQp6AxBCtqUn58/bNgwcXI6OTmFhYXJfnxzjQoNDZX94AAAPSFIAQA0gSAFnSFIQYNycnL69u0rzswHH3xw586dsh+fGgUAsB5BCgCgCQQp6AxBClpz8+bNrl27itPykUceiY6Olv341CgAQJkQpAAAmkCQgs4QpKAp169fb9eunTgnn3jiiV9++UX245tr1IoVK2Q/OABAlwhSAABNIEhBZwhS0I7ExMSmTZuKE7JevXrx8fGyH58aBQAoB4IUAEATCFLQGYIUNOLs2bPPPPOMOBubNm2amJgo+/HNNWrlypWyHxwAoGMEKQCAJhCkoDMEKWjBr7/++sQTT4hTsW3bttevX5f9+EajkRoFACgfghQA4H+ys7PDw8P9pkzp0b17m1atfty+vfDWXTt3Duzf/6UXX/zl+HHZlyZIQWcIUlBdTExMzZo1xXnYtWvXjIwM2Y9PjQIA3AuCFADgP27cuDFp4sSAJUs+GDfO2WAQty6dO5u3LvH3l+4Ut09mzpR9dYIUdIYgBXXt2rXrwQcfFCdhnz59srOzZT++uUatWrVK9oMDACoCghQAoAQ9e/SQ2tP58+fFl5s3bXrt1VdPnTy5etUqvylTpDvlRZCCzhCkoKJvv/3WyclJnIFDhw7Nz8+X/fjmGrV69WrZDw4AqCAIUgCAEiz88kspSH3/3Xdn4+O7dumSkpJi0xUJUtAZghTUEhwc7OjoKE6/8ePHm0wm2Y9PjQIAyIIgBQAowYGYGClIzZg+vV+fPocPH7aw89n4+NgDB9LS0u5lRYIUdIYgBVV8/vnnle6YPXu2LY5vNBp79+7t5eW1du1aWxwfAFBxEKQAACXIzs5u1LChs8Hg6uLy8YwZd9st9sCBbp6e5veWGjtmTGZmZvlWJEhBZwhSUN6UKVPEWefg4GCjEy8qKsrHx4fXRgEAZEGQAgCUrH+/flJmutsv64V9802rli0njB//+WefDRo4UNp5zOjR1hz80KFDrVu3fqaQ6tWri+dRNWvWLHzn888/f+bMGVn/WoBCxo0bJ07pwMBAtQdBhZCfnz9y5Ehxyjk5OdnotUvmGsW7mAMAZEGQAgCU7Iu5c6XGFFdSErp8+XK/Pn2SkpLM9wQGBEj7nzt7ttSDBwUFVbLOtm3b5PxbAUo5d+6cr69v4Z8RwEZycnIGDBggLpgPPPCAja6ZMTExUo1auXKlLY4PAKiACFIAgJLNnzdPCkzrSvo/23ft3HkpIaHwPSaTqWOHDmL/bVu3WnP8M2fOHC7k1VdfFc+m/v73vxe+8/fff5fnLwMAOpWZmfnSSy+J62eNGjX27dtniyWoUQAAWyBIAQBKEHfmTJtWraQgNXHCBCsf9daQIWL/vRER5ViR95ACgLJKTU19/vnnxcXz8ccfP3r0qC2WOHDggFSjli9fbovjAwAqLIIUAKConJycl3v2jNizx9PDw9lg8OjY0ZpHmUymDu3bu7dokZWVVY5FCVIAUCZXrlxp3ry5uHI+/fTTcXFxtlgiNjaWGgUAsBGCFACgqNmzZv3r00/FH/ymTpVeJHX16tVSH7Xjxx/Fnt+GhZVvUYIUAFjv/PnzLi4u4rLZqFGjhL/+ArVczDUqNDT09p3fDYyIiDCZTLZYCwBQARGkAAB/sTcion+/fnl5eeLPW7dskYKU+IO0df26dSX+Rl56evpzbdtO8/Mr97oEKQCw0smTJ+vWrSuuma1atUpOTrbFEocOHZJq1LJly6R7PvvsM7Hi5s2bbbEcAKACIkgBQEVnMpmio6Li4+PFn8+cPt2zR49r//1cMPEHKUj9/b33xJcHY2N9hw8v8QgjfX3HjB5dUFBQ7jEIUgBgjdjY2Fq1aokLpoeHR3p6ui2WMNeokJAQ853SVdrf398WKwIAKiCCFABUdD9s2yZVpxe7dm3buvXJkycLb/Xq2VPaOuKdd7p26ZJ87VrxI/xr9mzf4cNzc3PvZQyCFACUas+ePQ899JC4Wnp7e9+6dcsWS5hrVHBwcOH7CVIAAHkRpACgojt+7JiUnJq4ukZGRhbZ+s2GDdLW59u1K/FNc4MCA++9Rt0mSAFAab7//vvKlSuLS+WQIUPy8/NtscThw4dLrFG3CVIAALkRpAAAtxMSEnb8+OPd3rk8Ojp629atJX523vp160a8886916jbBCkAsCg0NNTR0VFcJ99//30bvbP44cOH+/Tp4+XlFRQUVHwrQQoAIC+CFACgnH7Ytm2kr2/hGiWeI124cKF8RyNIAcDdzJ8/v9Idn3zyiY2W+Pnnn6UaFRgYWOIOBCkAgLwIUgCA8oiMjHzv3XeL1KhFX321d+/e8h2QIAUAJZo2bZpUoxYtWmSjJY4cOdK3b18LNeo2QQoAIDeCFACgzA4dPNjE1bVLp049unWTbi927ereokX7Nm3K/bYmBCkAKEJcUaVr4/3337969WobrWKuUQEBARZ+GZAgBQCQF0EKAFA2ly9fbu7mJr3TeZHbZ3PmlPuwBCkAKCwnJ6d///7iwli1atWtW7faaJWff/5ZqlFLly61/NZUBCkAgLwIUgAATSBIAYDZzZs3u3fvLq6KNWrU2Ldvn41WMb+Leak16jZBCgAgN4IUAEATCFIAILl+/Xrbtm3FJbFOnTrHjh2z0SqHDh3y8fGxskbdJkgBAORGkAIAaAJBCjojnuGnpqaqPQXsz6VLlxo3biyuh88880x8fLyNVjHXKMvvG1UYQQoAIC+CFABAEwhS0Jk1a9aIUzoyMlLtQWBP4uLinn76aXHmNGvWLDEx0UarHDx4sKw16jZBCgAgN4IUAEATCFLQGZ69o6wOHz782GOPidPm+eefT0lJsdEqsbGxUo0KDAy0vkbd5pQGAMiNIAUA0ASCFHSGZ+8ok4iIiOrVq4tzplevXpmZmTZapdw16janNABAbgQpAIAmEKSgMzx7h/W+//77KlWqiBNm0KBBubm5NlolJibGXKPK8XBOaQCAvAhSAABNIEhBZ3j2DiuFhIQ4OjqKs2XMmDFlfdWS9aKjo++lRt3mlAYAyI0gBQDQBIIUdIZn77DG3LlzK93xySef2G6VqKgoqUYFBQWV+yCc0gAAeRGkAACaQJCCzvDsHZaZTKaJEyeKk8TR0dGm54nRaLz3GiWMGTNGTBsQECDXYACACo4gBQDQBIIUdIYgBQvy8/OHDh0qzhAnJ6f169fbbiGj0di7d+97r1HCqVOnRowYkZycLMtgAAAQpAAAmkCQgs4QpHA3t27d6t27tzg9HnzwwfDwcNsttH//fm9vb1lqFAAAsiNIAQA0gSAFnSFIoURpaWkeHh7i3KhZs+aBAwdst5C5RgUHB9tuFQAAyo0gBQDQBIIUdIYgheKuXr3q7u4uToy6deuePHnSdgvt27ePGgUA0DiCFABAEwhS0BmCFIo4f/58/fr1xVnRoEGDP/74w3YLRUZGSjUqJCTEdqsAAHCPCFIAAE0gSEFnCFIo7Pjx40888YQ4JVq3bp2UlGS7hX766SdqFADALhCkAACaQJCCzhCkYLZv374aNWqI88HT0zM9Pd2mC1GjAAD2giAFANAEghR0hiAFyebNm6tWrSpOhv79++fk5NhuIWoUAMC+EKQAAJpAkILOEKQgLFu2zNHRUZwJo0aNys/Pt91C1CgAgN0hSAEANIEgBZ0hSGHOnDmV7pg5c6ZNF9q/f79Uo5YtW2bThQAAkBFBCgCgCQQp6AxBqiIzmUzjx48XJ4Cjo+PixYttuhY1CgBgpwhSAABNIEhBZwhSFVZubu7gwYPFd9/JySksLMyma1GjAAD2iyAFANAEghR0Zv/+/e7u7idPnlR7ECgqMzOzV69e4mr20EMP7d6926ZrGY1GahQAwH4RpAAAmkCQAmDvrl+/3r59e3Epe+yxxw4fPmzTtcw1KjQ01KYLAQBgIwQpAIAmEKQA2LVLly41adJEXMcMBkNcXJxN1zIajb1796ZGAQDsGkEKAKAJBCkA9uv06dNPP/20uIi5ubklJibadC1qFABAHwhSAABNIEgBsFMHDx6sXbu2uIJ16NAhJSXFpmupWKMKCgpu3Lih8KIAAB0jSAEANIEgBcAehYeHV6tWTVy+vLy8srKybLqW0Wj08fFR67VRYlHx14yKilJ+aQCALhGkAACaQJACYHfWr1/v5OQkrl1vvfVWXl6eTdeKiopSsUbd/u9V2t/fX5XVAQD6Q5ACAGgCQQqAfVm4cKGDg4O4cE2aNMlkMtl0LdVr1G2CFABAbgQpAIAmEKQA2AuTyeTn51fpjgULFth6uejoaKlGLV++3NZrWUCQAgDIiyAFANAEghQAu5Cfnz9s2DBxvXJyclqzZo2tl4uJidFCjbpNkAIAyI0gBQDQBIIUAO3Lysp65ZVXxMWqWrVq4eHhtl5OOzXqNkEKACA3ghQAQBMIUgA0LjU1tWPHjuJK9eijjx48eNDWy5lr1IoVK2y9ljUIUgAAeRGkAACaQJACoGWJiYnNmjUTlymDwRAXF2fr5TT12igJQQoAIC+CFABAEwhSADQrLi7OYDCIa1SzZs0SExNtvZxG3sW8CIIUAEBeBCkAgCYQpABo08GDBx999FFxgerUqVNqaqqtlzPXqNDQUFuvVSYEKQCAvAhSAABNIEgB0KDw8PBq1aqJq5OPj8+tW7dsvZxma9RtghQAQG4EKQCAJhCkAGjNunXrnJycxKXJ19c3Pz/f1stpuUbdJkgBAORGkAIAaAJBCjpz6NChVq1axcfHqz0IymnhwoUODg7iuvTRRx8psFxUVJRUo5YtW6bAcuVAkAIAyIsgBQDQBIIUdGbUqFE8e7dTJpPJz89PfPscHR0XL16swIrmGhUSEqLAcuVDkAIAyIsgBQDQBIIUdIZn73YqPz9/2LBh4ntXuXLlsLAwBVa0ixp1m1MaACA3ghQAQBMIUtAZnr3bo6ysrFdeeUV846pXrx4REaHAikaj0S5q1G1OaQCA3AhSAABNIEhBZ3j2bndSUlI6dOggvmt16tQ5evSoAiuaa1RwcLACy90jTmkAgLwIUgAATSBIQWd49m5fEhISmjZtKr5l9evXP3v2rAIr2leNus0pDQCQG0EKAKAJBCnoDM/e7ciJEyeefPJJ8f1q3bp1UlKSAiuaa1RQUJACy8mCUxoAIC+CFABAEwhS0BmevduL/fv3P/LII+Kb9eKLL2ZkZCiwotFo7N27t33VKGHPnj2tWrX67bff1B4EAKATBCkAgCYQpKAzBCm78N1331WpUkV8pwYPHpybm6vAinZaowAAkB1BCgCgCQQp6AxBSvsWL17s6Ogovk0ffvihyWRSYEVzjQoMDFRgOQAAtIwgBQDQBIIUdIYgpWUmk2natGniG+Tg4LBgwQJlFqVGAQBQGEEKAKAJBCnoDEFKs/Ly8t5++23x3XFyclq/fr0yi1KjAAAogiAFANAEghR0hiClTTdv3uzVq5f41lSvXn337t3KLEqNAgCgOIIUAEATCFLQGYKUBiUlJbVt21Z8X+rUqXP06FFlFqVGAQBQIoIUAEATCFLQGYKU1pw7d65BgwbimyL+U/xZmUWpUQAA3A1BCgCgCQQpKCw7O/vq1au2Oz5BSlOOHDlSp04d8R1p06ZNUlKSMotSowAAsIAgBQDQBIIUFPaPjz7q7ulpu+MTpLRj9+7dDz30kPh2vPTSSzdv3lRmUWoUAACWEaQAAJpAkIKS4s6ccXnmmQbOzjk5OTZagiClEWvWrHFychLfizfffDM3N1eZRalRAACUiiAFANAEghSU9MbrrzsbDOIWd+aMjZYgSGnBF198UemOSZMmmUwmZRY1Go3e3t7UKAAALCNIAQA0gSAFxYTv2CHVKHHbtnWrjVYJDg4Wp3R4eLiNjg/LTCbT2LFjxbfAwcFh4cKFiq1LjQIAwEoEKQCAJhCkoIzs7OxOHTqYg9T8efNstJDJZEpJSbHRwWGZ+C73799fXFIqV668YcMGxdalRgEAYD2CFABAEwhSUMbir79u0axZvz59pCA1auRItSeCzFJTUz08PMT1pEaNGnv37lVsXWoUAABlQpACAGgCQQoKuHLlStNGjZaFhMydM0cKUjb9oD0o79KlS25ubuJi8re//e3XX39VbF1qFAAAZUWQAgBoAkEKChj3/vtdu3TJzc3d9P33UpCy6QftQWEnT5586qmnxJWkadOmCQkJiq1LjQIAoBwIUgAATSBIwdZ+/vlnZ4Nhb0SE+POpkyfNbyNluw/ag5L27dv3yCOPiMtI586dU1NTFVu34tQo8Tdt06bNhQsX1B4EAKATBCkAgCYQpGBTJpPJ28vr7TfflL7Mzs52eeYZW3/QHhTz7bffVqlSRVxD+vfvL765iq1bcWqUMGrUKPEv7O/vr/YgAACdIEgBADSBIAWbCvvmmwbOzr///rv5nq5dutj6g/agjIULFzo6OooLyLhx40wmk2Lr7t+/v+LUqNv/vUoTpAAAciFIAQA0gSAF20lPT2/TqtXH//hH4TtHjRwpBan33n1Xpblwr0wm0+TJk8Wlw8HBYcGCBUouXaFeGyUhSAEA5EWQAgBoAkEKtvPpP//p3qLFjRs3Ct85f948PmjPruXk5AwePFhcNypXrrxhwwYllzYajb17965QNeo2QQoAIDeCFABAEwhSsJHz5865urisXLGiyP0/bNtm/qC93NxcVWZDuaWnp3fr1k1cNB555JG9e/cquXTFrFG3CVIAALkRpAAAmkCQgo0Me/ttVxeXrxctWuLvX/j2j48++t8H7cXFqT0myuDKlSstW7YUV4wnn3zy119/VXJpo9Ho4+NTAWvUbYIUAEBuBCkAgCYQpGALkZGRzgZDj27dSryZgxQftGdH4uLi6tWrJy4Xbm5uCQkJSi4dFRVVYWvUbYIUAEBuBCkAgCYQpCC73Nzcbp6ebw0ZcrcdOrRvzwft2ZeYmJhatWqJa4WHh0dqaqqSS0dHR1fkGnWbIAUAkBtBCgCgCQQpyC4kONjZYDhy5Mjddhg8aBAftGdHNm/e/MADD4gLxYABA7Kzs5VcOiYmpoLXqNsEKQCA3AhSAABNIEhBXteSkpq7uQ19800L+8yYPp0P2rMXS5YscXR0FFeJ8ePHm0wmJZemRkkIUgAAeRGkAACaQJCCvCZ+8IGzwXDs6FEL+ywPDeWD9rTPZDJNmjRJXB8cHBy+/PJLhVc/cOAANUpCkAIAyIsgBQDQBIIUZHQgJsbZYBg8aJDl3aS3PJdup0+dkneGhISEESNGKPw+R/qTnZ3dv39/cXGoUqXKt99+q/DqsbGxUo0KCgpSeGkNIkgBAORFkAIAaAJBCnLJzMzs0qmTs8GwYf16y3seO3rUHKRK3bmsJk6cKE7p4OBgeQ9boVy/fv2FF14Q/4w1a9Y0Go0Kr06NKoIgBQCQF0EKAKAJBCnIIjs7e6Svr9SYvg0Ls7yz/+LF5iDV18cnJydHxkl49n6Pzp075+rqKv4N69Wrd+bMGYVXP3jwIDWqCE5pAIC8CFIAAE0gSOHeHT1ypFOHDubG1MTVddjbb0dHRxffc/zYsS/37GneU7q98PzzH02bJtcwPHu/F7GxsY8//rj4B2zVqtWVK1cUXv3QoUPUqOI4pQEA8iJIAQA0gSAFneHZe7lt2rTpwQcfFP96PXv2zMjIUHh1atTdcEoDAORFkAIAaAJBCjrDs/fyWbRokaOjo/inGz58eF5ensKrU6Ms4JQGAMiLIAUA0ASCFHSGZ+9lVVBQ8MEHH1S6Y9asWcoPQI2yjFMaACAvghQAQBMIUtAZnr2Xya1bt1599VXxL+bk5LRixQrlB6BGlWrJkiXiGxQREaH2IAAAnSBIAQA0gSAFnSFIWS85Ofm5554T/1zVq1fftWuX8gNQo6xRUFCQmpqq9hQAAP0gSAEANIEgBZ0hSFkpPj7excVF/FvVrVv3+PHjyg9grlHBwcHKrw4AQIVFkAIAaAJBCjpDkLJGTEzMo48+Kv6hmjZtevHiReUHOHjwoFSjQkJClF8dAICKjCAFANAEghR0hiBVqo0bN1atWlX8K3l4eKjyu2CxsbHUKAAA1EKQAgBoAkEKOkOQsmz+/PkODg7in+j111/PyclRfgBzjVq2bJnyqwMAAIIUAEATCFLQGYLU3eTn548ePbrSHZMnTzaZTMrPQI0CAEB1BCkAgCYQpKAzBKkS3bx508vLS/zL3HfffWp9pF1MTIxUo0JDQ1UZAAAA3CZIAQA0giAFnSFIFXflyhV3d3fxz1K9evXw8HBVZqBGAQCgEQQpAIAmEKSgMwSpIk6cOPHUU0+JfxPxn7/88osqM5hr1PLly1UZABYs8ff3mzq1xNtH06bNnzdv9apVhw8dUntMAIBsCFIAAE0gSEFnCFKF7d69++GHHxb/IO7u7pcvX1ZlhujoaKlGrVixQpUBYFleXl5CQsInM2c6Gwzm25uDB38xd+6n//znSF/fRg0aiHu6dOq0etUqtYcFAMiAIAUA0ASCFHSGIGUWGhp6//33i38NLy+vjIwMVWagRtmL1NRUc43q5ulZUFBg3nThwgVPDw9p09eLFqk4JABAFgQpAIAmEKSgM59++qk4pdevX6/2IGoymUzTpk2TPlBv9OjR+fn5qoxhNBqlGrVy5UpVBoD1Tpw4YQ5Sc4r9N4Jx/37z1ujoaFUmBADIhSAFANAEghR0Jisra9euXXl5eWoPoprs7OxBgwaJn2tHR8cFCxaoNQY1yr58GxZmTk4xMTFFtoqTqn69etLW6X5+qkwIAJALQQoAoAkEKUBPrl+/3qlTJ/FD/eCDD27atEmtMYxGY+/evb28vFbxrkN2YuIHH0i9ya1x49zc3OI7NGvSRNph6FtvKT4dAEBOBCkAgCYQpADdOHv2rKurq/iJrlOnziH1PhbNXKNWr16t1gwoq3atW0u9yXf48OJb09PSzK+fmjF9uvLjAQBkRJACAGgCQQrQhwMHDjz22GPix7lJkyYXLlxQawyj0ejt7U2Nsi+nT50y96YSP0ovPDzcvMPWLVuUnxAAICOCFABAEwhSgA5s3LixatWq4me5a9euN27cUGsM82uj1q5dq9YM+nPhwoWpU6dmZmbabomApUvNvenixYtFtmZnZ3t7eUlb33j99Yr8Bm0AoA8EKQCAJhCkAHs3b948BwcH8YM8dOjQEt/9Rxn8pp6NTJw4UXxzly1bZrslBg0cKPWmLp07F9mUfO3a8KFDpa1vDRmSlpZmuzEAAMogSAEANIEgBdiv/Pz8UaNGVbpj9uzZKk7Cu5jbjnSV9vf3t9HxMzMzXV1cpOQ07v33z58/Hx8f//PPPy8LCfn7e+81b9q0ccOGQ998c99PP9loAACAwghSAABNIEgBdio9Pf2ll14SP79VqlRZt26dipOYa9TKlStVHEOvbB2kIvbsMf++XvHb8+3aHTp40EZLAwBUQZACAGgCQQqwRxcuXHBzcxM/vLVr196/f7+Kk1CjbM3WQerjGTOk9tS4YcO0Oy5fvnzs6NFlISGt3d2lTRMnTMjIyLDRAAAAhRGkAACaQJAC7E5sbGydOnXET66rq2t8fLyKkxiNRh8fHy8vr+XLl6s4hr7ZOkh5enhI1WnIG28U2XTm9OmWzZpJW/v16ZOfn2+jGQAASiJIAQA0gSAF2JewsDDpA/U8PT1TUlJUnMRco0JDQ1UcQ/dsGqQSEhLMv50XsHRp8R2+27jRvENgQIAtZgAAKIwgBQDQBIIUYEc+++wz6S3Mhw8fruIH6t0uVKNs+ulvuG3jILV29Wpzbzp96lTxHW7evGneYfCgQbaYAQCgMIIUAEATCFKAXcjNzR0+fLhUo+bOnavuMFFRUVKNCgkJUXeSisCmQWqkr68Um9q1bn23fZq4ukr7tGrZ0hYzAAAURpACAGgCQQrQvpSUFE9PT/GjWrVq1bCwMHWHMdeo4OBgdSepIGwXpPLy8pq7uUmxacL48SXuk3ztmvkVUs+1bSv7DAAA5RGkAACaQJACNC4+Pt7V1VX8nNapUyc2NlbdYcw1KigoSN1JKg7bBalDBw+aY9Om778vcZ8DMTH8yh4A6AxBCgCgCQQpQMv2799fu3Zt8UPq5uZ24cIFdYeJjo6mRinPdkFq3uefm2PTtaSkEvcZP3aseZ/NmzbJPgMAQHkEKQCAJhCkoDOZmZlhYWF5eXlqDyKDdevWVa5cWfyEvvTSS+np6eoOY65RgYGB6k5S0dguSHl7eUmlqbunZ4k7REdFmWvU6wMG5Ofnyz4DAEB5BCkAgCYQpKAzn376qTil169fr/Yg98RkMn3yySfSW5i/9957qoeAmJgYqUYFBASI2dQdpqKxUZC6ePGiOTYN7N+/+A7G/ftbP/ustEO/Pn2uX78u7wAAALUQpAAAmkCQgs7Y9CPJlJGdnf3GG2+Iv4Wjo+P8+fPVHud/NWrp0qXUKOXZ4pTOzc0dPWqUOUg1rF9/eWjob7/9dikh4Zfjx1etXDlo4EBpk0fHjiHBwTk5OTKuDgBQF0EKAKAJBCnojL0HqWvXrnXo0EH8FapVq7Zlyxa1x6FGqU/2U/qLuXPbt2ljrlFFbg3r1+/8wguDBg6c/OGHEXv2FBQUyLUuAEAjCFIAAE0gSEFn7DpInT592tnZWcz/t7/97ejRo2qP878aJf49qVFqsetTGgCgQQQpAIAmEKSgM/b77H3Xrl2PPPKIGN7d3f3y5ctqj0ON0gr7PaUBANpEkAIAaAJBCjpjp8/eFy9efN9994nJfXx8bt68qfY4//tMPWqU6uz0lAYAaBZBCgCgCQQp6IzdPXvPy8uTZhYmT56shbfsoUZpyqxZs8S5ERYWpvYgAACdIEgBADSBIAWdsa8gdf36dU9PTzFwlSpVVq1apfY4/xYVFUWN0pSMjIzdu3droVQCAPSBIAUA0ASCFHTGjoLU6dOnXVxcxLR16tSJjo5We5x/MxqNUo1asmQJNQoAAF0iSAEANIEgBZ2xlyAVHh5eo0YNMWqLFi0uXryo9jj/Ro0CAKAiIEgBADSBIAWdsYsg9dVXXzk6Ooo5+/Tpo4W3ML9dqEYtXbqUGgUAgI4RpAAAmkCQgs5oPEjl5ub6+vpKb2Hu5+enkfRjNBp79+5NjQIAoCIgSAEANIEgBZ3RcpBKTk7u3Lmz9Bbma9euVXuc/6BGAQBQoRCkAACaQJCCzmg2SJ08edLZ2VnM9n//93+xsbFqj/Mf1CgAACoaghQAQBMIUtAZbQap7du3P/zww2Iwd3f3hIQEtcf5D6PR6O3t7eXlFRAQQI0CAKCCIEgBADSBIAWd0WCQmjdvnvQW5v369cvMzFR7nP8w16jAwEBqFAAAFQdBCgCgCQQp6IymglROTs6wYcOktzCfMWOGdrrP/v37qVEAAFRMBCkAgCYQpKAz2glSqampHh4eYpiqVatu2LBB7XH+hxoFAEBFRpACAGgCQQo6M378eHFKBwYGqjvGqVOnGjRoICapW7fu4cOH1R2msMI1Su1ZAACACghSAABNIEhBZy5evDhp0qTr16+rOMOWLVuqV68ufrLatWt3+fJlFScpYt++fVKNCgoKUnsWAACgDoIUAEATCFKAjEwm06xZsxwcHMSP1VtvvZWdna32RP9jfm0UNQoAgIqMIAUA0ASCFCCXjIyMV199VfxA3XfffQsWLFB7nL+gRgEAAAlBCgCgCQQpQBbnz59v3ry5+GmqWbPmrl271B7nL6hRAADAjCAFANAEghRw7yIiImrXri1+lJo2bRofH6/2OH9hNBqpUXYtLS1t48aNBQUFag8CANAJghQAQBMIUsA9Wrhw4X333Sd+jry9vdPT09Ue5y/MNSo4OFjtWVBOs2bNEmdXWFiY2oMAAHSCIAUA0ASCFFBu2dnZb7/9dqU7PvroI5PJpPZEf2E0Gnv37k2NsnfSVdrf31/tQQAAOkGQAgBoAkEKKJ/ExMR27dqJH59q1app8NUr5hoVEhKi9iy4JwQpAIC8CFIAAE0gSAHlEBsbW7duXfGzYzAYjh8/rvY4RVGj9IQgBQCQF0EKAKAJBCmgrJYvX16lShXxg+Ph4XHt2jW1xynKaDT6+PhQo3SDIAUAkBdBCgCgCQQpwHp5eXljx46V3jTqvffeE1+qPVFRUVFR1CidIUgBAORFkAIAaAJBCrBScnKyp6en+HlxcnIKCgpSe5wSUKN0iSAFAJAXQQoAoAkEKcAap0+fdnV1FT8sjz/+uNFoVHucEkRHR1OjdIkgBQCQF0EKAKAJBCmgVN9+++1DDz0kflKaNGmSkJCg9jgliImJkWrUsmXL1J4FMiNIAQDkRZACAGgCQQqwID8/f+LEidKbRvXt2zc9PV3tiUpAjdI3ghQAQF4EKQCAJhCkgLtJSkrq0qWL+AFxdHScM2eOyWRSe6ISUKN0jyAFAJAXQQoAoAkEKeiMyWRKTU299+PExsY++eST4qejdu3au3fvvvcD2sKBAwekGhUaGqr2LLAVghQAQF4EKQCAJhCkoDNr1qwRp3RkZOS9HCQgIKBy5criOO7u7hcuXJBrNnlRoyoIghQAQF4EKQCAJhCkoDP3+Oz91q1bQ4cOld40SvxBfCnveHKhRlUcBCkAgLwIUgCgN2dOn167Zs2ykJDoqKjiW3NychSbJC0tzfqdCVLQmXt59v7HH3+4u7uLh1euXHnp0qWyzyYX8/tGUaMqAoIUAEBeBCkA0I/09PT33n23w3PPLV+27LM5c5wNBt/hwwu//3F6WtrgQYN+++03ZeaZOGHCL8ePW7kzQQo6U+5n7zt37qxVq5Z4bN26dQ8cOGCL2WRBjapoCFIAAHkRpABAJzIzM71ffrm1u/vVq1fFl8tDQ50NBnGL/e8T2mtJSV49e27dskWxkQ7ExAx9800rdyZIQWfK8ezdZDLNnj3b0dFRPLBz585//vmn7ca7R3ymXgVEkAIAyIsgBQA6MXXyZGeD4duwMOnL7T/8IL5s7uaWkpIivkxNTe3RrdvcOXOUHCk/P79506aHDx+2ZmeCFHSmrM/e09LSvL29pTeNGj9+fF5enk3HuxfmGhUSEqL2LFAOQQoAIC+CFADoQVxcnLPB0K5169zcXPOdvxw/nn7nXZwyMzP79O7dr2/f/Px8hQcb+tZbY0aPtmZPghR0pkzP3k+cONGgQQOxf7Vq1datW2fr2e5FdHQ0NapiGjdunDhFg4KC1B4EAKATBCkA0IPxY8c6Gwx+U6eWuPXdESPq16t38uRJhacS5s+b17RRI2s+IIwgBZ2xPkitX7++WrVqYmcXF5dff/1VgdnKjRpVkZ09e3by5Mll+rQKAAAsIEgBgN1LSEho4OzsbDDs2rmz+NagwMB/t6opU5QfTPj+u+/E6uE7dpS6J0EKOmNNkCooKJg4caL0a3peXl6pqamKjVcOUVFRUo0KDg5WexYAAGD3CFIAYPcWffWVs8HQwNk5MzOzyKYzp0+L+8Xt8qVLqsx29MgRMdvEDz4odU+CFHSm1CCVlJTUvXt3sY+Dg8PMmTMLfyCmBlGjAACAvAhSAGD3evbo4Www9HrppSL3i+e3/fr2FZtGjxqlymDC+XPnxABiwlL3JEhBZywHqX379tWtW1fsUKdOnT179ig8W1kZjUZqFAAAkBdBCgDsUkxMzBJ/f3GbP2+es8Egbj26d5fuETfpg+22btkibfopMvJuxzl39mzAkiVD3njjubZtB/bvX/g90dPT0j6aNq1Lp04zpk8v95xJSUliAFcXl8JHLhFBCjpztyBlMpnmzJlz3333ia0eHh5XrlxRZTzrmWsU72YNAABkRJACALsUGBAw4p13xM3Tw0OqTt5eXtI94hYdFSX2eblnT3G/e4sWd/twvW82bPjnJ58s/vrrjh06SAfZvGmTtOny5cvmI4tbud/FNj0tTTpC3JkzlvckSEFnSgxSycnJvXr1kn5Nb/r06cp/8GVZGY3G3r17U6MAAIDsCFIAYN/GjB4tFZ8iH6IXHR0t3T9+7NhSDxK+Y4e087j33xdfZmVleXt5fbNhQ0xMzMf/+MfKFSvKPd6ff/4pHXnfTz9Z3pMgBZ0pHqTED9RTTz0l7qxVq9b27dtVnM1K1CgAAGA7BCkAsG+dX3jB2WBwa9y4yEstpvn5SSVo65YtpR4kOzu7UcOGYmePjh3Flx9OmBCwZIk1q2dkZJw5fdrCDufPn5fG+GHbNsuHIkhBZ4oEqfnz599///3innbt2l24cEHd2axhrlGBgYFqzwIAAHSIIAUAdiwlJUXKPYMGDiyyqX2bNtImsY81h3p9wABp/++/++7tN9+0vPO6tWsnf/hh1y5dxP5vDRliYc+ff/5ZOuyG9estH5MgBZ0xB6m0tLR+/fpVumPcuHGlvp+aFlCjAACArRGkAMCORUZGSrln3uefF74/MTFRur9Thw5WHuqrBQukhzzbvPnlS5esecirPj5i/2CLv8uzZfNm6bCl/t4fQQo6I53Sfn5+Li4u4g/Vq1ffuHGj2kNZxWg0ent7SzXKZDKpPQ4AANAnghQA2LGFX34p5Z69e/cWvj9izx7p/tGjRll5qOioKOkh//joIysf4nXnTdMtv1v5En//Im+XbpaUlHS2kEGDBokn7R9++GHhO69fv27lMIDWSEFK+jW9Fi1a/Pbbb2pPZJXCr42iRgEAANshSAGAHRs+dKiUe27cuFH4/nVr10r3L/76aysPdevWrYb164uHjBo50pr9k5OTxc7t27SxvNu4998v8U3Nw8LCnJycKpWmatWqkZGRVv4VAO3IyMiQXhgl+Pr6ip8vtSeyCjUKAAAohiAFAHasTatWzgZDd0/PIvcHBgRY/47mkrS0tOZubtY0Jsn3330ndp44YYLl3aT3mRK3y5cvF75/165dTz755COFVK5cWSpQhe+sV6/e4cOHrfwrABrx66+/urq6ivPZwcFhzpw5ao9jraioKB8fH2oUAABQBkEKAOzV5UuXpNYz+cMPi2xatHChtOnY0aNWHm3smDEtmjWTHnUpIaHU/aWXPm3ZvNnCPhkZGdIBrYlcvIcU9CE0NPSBBx4QJ7Orq+uvv/6q9jjWokYBAACFEaQAwF79uH27lHu+2bChyKaAJUukTYmJidYcauuWLf369Plu40bzB+1Z3l88X2397LNiT8vv8bR3717pgGPHjCl1BoIU7F16evqQIUOkX9MbNGhQRkaG2hNZKzo6mhoFAAAURpACAHv1r08/lXJPfHx8kU1r16yRNolnyKUe5/KlS106d05MTExKSpIeNXXyZMsP+eX4cbGb98svW97tHx999J/3XI+IKHUMghTs2sGDB+vXry/O4WrVqgVZ/OhJrYmJiaFGAQAA5RGkAMBeDRowwNlgeLZ58+LPISMjI6USlJuba/kgeXl5/fv1Mwejbp6e4lFdu3SRvszIyJj4wQfFH/X1okVit7mlvTmOR8eOYre2rVuLVUr96xCkYKcKCgrmzJkjfZqeu7t7XFyc2hOVQeEapfYs0Dpxqhf5AA0AAO4FQQoA7JJ4YtC8aVNng8F3+PDiW+Pj46UglZ2dXXzrtaSkvRERWVlZ4s9TJk0q/El80/38pAf+/vvveXl5I319Dx86VPwIr736qtjnQEyMhQnPnD4tHSokONiavxFBCvbo8uXLnp6e0q/pffDBBzk5OWpPVAYHDhygRsF6oaGh4jyPiopSexAAgE4QpADALv3+++9S7lm1cmXxrdnZ2a4uLv/+lb20tOJbX+zaVWxq2qhRj+7dx73/fuFNu3bulA7r6eHR+5VXCrcqM3HMBs7Obo0bW375ldS22rZubeUH3hOkYHc2bdpUq1Ytcd7WqVNnx44dao9TNtQolJV0lfb391d7EACAThCkAMAufRsWJpWjCxculLiD9At958+fL75p2NtvS48d+tZbRV5ClZOT06VTJ2nrJzNnlnhk6c3U3xk2zMJ4GRkZzZo0Ebvt2b3byr8RQQp2JCsrSzpjhR49ely9elXticomNjaWGoWyIkgBAORFkAIAuzRj+nTpdUx322Gpv7/Y4dDBg8U35ebm/hQZefjQofz8/OJbk69d27xp04kTJ+525CmTJokjr1i+3MJ4IcHBYp+ZH39s8S/xFwQp2ItffvmlSZMm4nStXLnyvHnz7O6NwKlRKB+CFABAXgQpALBLXj17OhsMQXd/Pnny5Emxw+pVq2RfukP79nd77ZXk+vXrLZs1e7lnzxLfwepuCFLQPpPJtGjRoipVqohztWHDhj///LPaE5XZwYMHpRplXx8FCC0gSAEA5EWQAgD7k5qa6vLMM26NG5f4FlES8cy58wsvTJk0Sd6ljxw5Ir0zlIV9/KZMadqo0bmzZ8t0ZIIUNC4pKalXr17Sr+kNHTo0IyND7YnK7NChQ9QolBtBCgAgL4IUANiBtLS09PR085fr161zNhg+njHD8qMCAwK6e3rKNcMP27bN/Pjj1s8+K5ZuWL/+vC++2PT998V3Cw8Pb9akSXR0dFmPT5CClu3cubNOnTriFH344YfXr1+v9jjlQY3CPSJIAQDkRZACAK1LTEx0a9y4UcOGvxw/fvvOS598vL1btWx5LSnJ8gPT0tKau7nFx8crMua/ibVeeP75o0eOlOOxBCloU05OzoQJE6QXRj333HMWfllVy6hRuHcEKQCAvAhSAKB1hw8dkj727sft28WXa1evbli//t6ICGse67948deLFtl4wP9ITEz09vI6dfJk+R5OkIIGxcXFubu7izPT0dHRz88vLy9P7YnKgxoFWRCkAADyIkgBgNYVFBQMeO01Z4Ph60WLFn75pUfHjnv37rXysbdu3doZHm7L6f4n+dq1s/fwaiyCFDTFZDKJJ94PPvigOC3/9re/RUZGqj1ROR0+fJgaBVkQpAAA8iJIAYAdyM3NDQ8PDw4K2rVzZ1ZWltrj2ARBCtpx8eLFbt26Sb+m17dv3+TkZLUnKidqFGREkAIAyIsgBQDQBIIUNGL58uUPP/ywOBtr1679zTffqD1O+VGjIC+CFABAXgQpAIAmEKSguitXrrzyyivSC6PEH65evar2ROVHjYLsCFIAAHkRpAAAmkCQgrrWrVtXs2ZNcRI+/PDDy5cvV3uce0KNgi0QpAAA8iJIAQA0gSAFtVy7dq1fv37SC6N69Ohx8eJFtSe6J9Qo2AhBCgAgL4IUAEATCFJQxebNmx9//HFx7j300EMBAQEmk0ntie4JNQq2Q5ACAMiLIAUA0ASCFBSWkpIyZMgQ6YVRnTp1OnfunNoT3StqFGyKIAUAkBdBCgCgCQQpKOnHH3+sW7euOOWqVq26YMGCgoICtSe6V9Qo2BpBCgAgL4IUAEATCFJQRnp6uq+vr/TCqPbt28fFxak9kQwOHz7cp08fahRsiiAFAJAXQQoAoAkEKSggMjKyXr164kyrXLnynDlz8vPz1Z5IBuYaFRgYqPYs0LM9e/a0atXqt99+U3sQAIBOEKQAAJpAkIJNpaenv//++w4ODuI0a9my5a+//qr2RPKgRgEAADtFkAIAaAJBCrYTFhYmvWOUk5PTjBkzcnNz1Z5IHtQoAABgvwhSAABNIEjBFs6dO9erVy/pHaNeeOGFU6dOqT2RbKhRAADArhGkAACaQJCCvHJycsTpVLVqVXFe1apVKyQkxGQyqT2UbKhRAADA3hGkAACaQJCCjPbt29ekSRPphVFDhgxJSkpSeyI5UaMAAIAOEKQAAJpAkIIskpOThw4dKqWoBg0a7NmzR+2JZEaNAgAA+kCQAgBoAkEK98hkMi1fvrx27driRKpcufKMGTOys7PVHkpm1CgAAKAbBCkAgCYQpHAvTv1/e3caJVV9J3zcjDHjzMQzyTEz8yZzWgGBgOIGaDQqLVHEqGA04JKgTkQzRhIVMYpIFBLjGDUZFxZZWhBFycQgKESJrA2ocAwiKK2gAcQFkEWUraV97uQ+U9PTNE11dXXdf9X9fE69qK77r7q/233FU99Ty+uvn3LKKfELo8rLy6uqqpKeKP8WL17cs2dPNQoAKA2CFABBEKTIzfbt22+55ZaDDjooOn++9rWvjRs3rpQ+vDxj0aJFmRpVkgcIAKSNIAVAEAQpcjBt2rTDDz88fmHUFVdcsXHjxqQnahZqFABQegQpAIIgSNEoq1evvvDCC+MU1bZt27lz5yY9UXN5+eWX1SgAoPQIUgAEQZAiS5s3b77hhhv+9m//NjphDj744KFDh+7atSvpoZqLGgUAlCpBCoAgCFLs144dO+65555//Md/jE6VAw888IorrnjvvfeSHqoZvfTSS2oUAFCqBCkAgiBI0YA9e/Y8+uij//qv/xq/R+873/nO8uXLkx6qealRAEBpE6QACIIgxb4899xzxxxzTJyiOnfuPGvWrKQnanYvvviiGgUAlDZBCoAgCFLs7ZVXXjnjjDPiFNWyZcsnnngiDXVm4cKFcY0aOXJkGo4XAEgnQQqAIAhS1LZ69epLL730C1/4QnRWHHrooffff38Jf3J5bWoUwZoxY0arVq3efPPNpAcBoEQIUgAEQZAiVudL9AYOHLh169akhyqQBQsWqFEEK/5XetiwYUkPAkCJEKQACIIgRdq+RK8ONYrACVIA5JcgBUAQBKnaVq9ePe3ZZzdu2JDl+s8++2zrXxXp+9p27NgxZsyYVH2JXh2VlZVqFIETpADIL0EKgCCkPEitXbt2+rRpd991V5/vf/+4o49uUVYWXVatXJnl3X9z333R+iNatFiZ9V0CsWHDhjvuuOOf/umfUvUlenWoURQFQQqA/BKkAAhCyoPUYxMmPDJ27Ihhw0464YS4RkVXsrzv+vXr27dtG91l0MCBzTpkfq1YsaJv374HH3xwnKK+8Y1vTJw4MYU5prKyskePHmoU4ROkAMgvQQqAIKQ8SGX8529+Ewepnw0YkOVdbr7ppmj9Ue3aZf8Wv2TNnDnz3HPPjb9BL9K1a9fp06ens8WoURQRQQqA/BKkAAiCIBW74brr4iD1zNSp2ayvqqpqdfjh0foHH3iguWdrourq6okTJx533HFxh/rSl750+eWXL126NOm5EqNGUVwEKQDyS5ACIAiCVOybnTu3KCtredhhmzdvzmb9FZddFq2P7rVjx47mni1nW7du/fWvf/31r389TlGHHnrooEGD3n///aTnSlJlZeV5552nRlFEBCkA8kuQAiAIxR6kVq9ePXv27AULFjTlQVa88Ub88qie552Xzfr5lZXx+v/63e+ast/m85e//OX6668/5JBD4hTVpk2bkSNHbt++Pem5EjZv3ry4Rj388MNqFMVCkAIgvwQpAIJQ7EHqgfvvb1FW1un445vyICNHjIgD07333LPfxTU1Ned07x4tPvuss/bs2dOU/eZdNNvChQt79+594IEHZj4o6plnnhFfPlejKFqCFAD5JUgBEARBKnLJRRfFQWrxokX7Xfz7//qveHHlvHlN2Wl+vfnmm4MGDWrRokXcoQ466KA+ffosWbIk6blCUbtGJT0LNI4gBUB+CVIA/K+dO3c+99xzA2++udsZZ3Q6/vjp06bV3jrj+ecv6tXrrDPPXPrqq3nfdVJB6u1Vq0YOH/6DSy/9ZufO0dHt3r07s+njrVtvu/XW8lNPHTxo0H4fp+lB6tNPP23TqlX0IB3at6+urm54cfSXOvnEE6PFl/fpU/v2fB1OY23YsOGBBx444YQTDvgfX/3qVwcOHJjyD4qqY+7cuXGNGjVqVNKzQKMJUgDklyAFwP+3ZcuWm268ceTw4Zkveis/7bTM1uHDhsU3Rpchd9yR970nEqQmPfnkL4YMeejBB085+eT40J6ePDnetG7dutO7dMkc8tatWxt+qKYHqT/NmBHv6+q+ffe7eNhDD0UrWx1+eNWKFc1xOFnavHnzpEmTzj333C9+8Ytxh/q7v/u73r17T5kyZdeuXXnZRclQoyh2ghQA+SVIAVCP7t26xeXinXfeiX58evLk711wwevLl0949NGBN98c35hfyb5l77k//jE+3ut+8pPox+3bt593zjmTnnxy4cKFt//85+PHjdvvIzQ9SN12663xDI9NmNDwyo8++qhD+/bRyp8NGFDvgqYfTgOqq6vnzp07aNCgE0444W/+5m/iDvXFL36xe/fujz766LZt25ry4KVKjaIECFIA5JcgBUA97v/tb+Oi8Yennlq1cmXX8vJNmzY16x6TDVI7d+5s27p1dLxdTjkl+nFA//4jhw9v1CM0PUhFu45/52vWrGl45eBBg6Jl7du2/fDDD+td0PTD2VtVVdUDDzxw3nnnffnLX868L++ggw7q0qXLQw89tGHDhiY+fgnL1KjRo0cnPQvkTpACIL8EKQDq8eLChXEcGTxo0IXnn7948eL93qWmpuadt9/+6KOPcttj4h9qfnHv3pkGV+eDmbLRxCAV/er2fptkvd5eteqIFi2ilffde28Dy5p4OJ//9XVVCxcufPDBBy+77LKysrIDamnXrt1Pf/rTZ5991uuh9mvOnDlqFKVBkAIgvwQpAOqReYlNm1atbh88uIGVb7755m/uu++Siy7qcOSR0fpXXnkltz0mHqT+8ze/iQvOsR06rHv33X0tW7169dQpU/a+XHvNNf/9eeRHHlnv1tmzZze890cqKjIFsOGVV/ftGy3r3LHjp59+2vTDiW3cuPG1116bNm1a9FSzf//+PXv2bNeu3YEHHlg7Qv3zP//zJZdcUlFR8e7+Ho2M6O8e16gxY8YkPQs0lSAFQH4JUgDUr9eFF8ZFI5s3682ZPTtaefRRR3322WfZPPiiRYs6dux4eC2HHHJI/NVstW886aSTVtT60O5mtWD+/Ph4f37bbQ0se2LixMxHg2d/6fbtbze89ysuuyxe+acZMxpYtujll+NlEx9/POfDGTBgQPzr/frXv/6Vr3zl7//+7w+oz5e+9KXobxQ9BR09evTSpUtramoa3iN1jBw5Mv71fu1rXzu8MTp16rRkyZJG7evDDz88++yzG7WXWJs2bSZNmtTYQ7vuuuty2Ffk1ltvbey+xo8f36pVqxz29d3vfveTTz5p1L72/ncpS507d27sv1RN+ZNNnTq1Ufv6/K8tKYd9Hf5//2SCFAD5JUgBUL977r47LhpVWTzRmvH889HKf7/66iwffOzYsfVGkDq+8IUvTJ8+vWnHka0dO3a0btlyv0fRHEFq586d7dq0iZZFAzT8FPr8Hj3iR9tv+GvgcFq3bl3n9/zlL3+5bdu25eXlV1xxxV133fXUU0+9/vrru3fvbngXNGD27NnHHHNMNid5vZ588slG7W7p0qUHH3xwbvvq169fY4+uRYsWue3r2GOPbey++vTpk9u+/uEf/mFfH7K2L1n+u7S3HP6lasqfbND+Xke5t3/5l3/JbV+1/2QVFRXRLfPnz2/s3gGgXoIUAPW77957s3wxzuf/8zHbjz/2WPaPv27dulW1XHLJJdFTnQEDBtS+8f3332/CETTO1q1b43cdntipUwPLqqurP6nPvffcE92343HH1bt1x44dDTzmvLlz41/1Rb16NbBs6pQp8bJZM2c25XCiYeJf7+rVqzdt2vTxxx/v99FolFmzZsXv1Lv33ntXNV70n0YOO/3oo49y2Nfbb7+dw2vfPv300xz2FWn4P4R67dmzJ7d9bd68ubH7+nyvf5eylNu/VLn9yXL7ktNC/skAIEuCFAD1qFqxotPxx8f548b+/fe7Pv6GuHfXrs15j4l/htRP+/U7+qij4kPO4UCa8qHmvxgyJN7vsIce2teaXbt2nfatb0VrLr344mwes4mHQ84yNWrs2LFJzwIAEC5BCoC6du3a9Z3u3We+8MLpXbq0KCvrcsopDa//y1/+Ei2LFjdlp8kGqalTplx4/vlP/f73mW+ma+wjNCVIndm1a7zfpUuX7mvN6FGj4jXLli3b7wM2/XDIzcyZM+MaVVFRkfQsAABBE6QAqOuXQ4f+6s47oysDb7klLhoffPBBA+vHPfJItKbhL+PbrwSD1Lp33y0/7bT33ntv/fr18fHe8rOfNfZBcg5S69ati3fa8dhj9/XmqS1bthzboUO0pv/11+//AfNxOOQg89oo36kHALBfghQA/8esmTN7XXhhdXX157U+tCi6Em99YuLEvT/A6N8uvzxa88Kf/tSU/SYVpKIjjY43c1DfPv306Fi6lpfHP27btu3GG27I5nFyDlITH388/iVf95Of7GvNL4cOjRZ8o3Xr/X66UL4Oh8aaPXt2XKOGDRvmGwkBAPZLkAJIu+jJ84L581euXBldX/HGG927dduwfn28acP/vMTm2muuiX58+aWX+v7wh3XuvmvXrvZt27Zp1aqx37BeRyGDVHRcs2bO3L59e3T95ptueujBBzObBg0cGB/yW2+9VV1dfXXfvosXLcrmMXMOUnHOa+Aj4desWdP2iCOiBXffdVfBDodGydSo4cOHq1EAANkQpADS7tlnnombxZldu3bu2HH58uW1t57TvXu89aorr+xaXr5xw4Y6d59fWRltvbh37yaOUcggFX9mU/u2bbudcUad1yXNeP75+HhP79Klx7nn1o47DcstSGVegxZdnp48ud41/a69Nn5D376+Dq85DofsZWrUiBEj1CgAgCwJUgBp9+qSJXGzaNemTfTUus7WSU8+GW896YQTqqqq9r77nb/4RcNfD5elQgapzIuSrrjssp07d9betGvXrvJTT423Drnjjuwfs1FB6vHHHvvJtdeWn3ZapkbFRSm68RdDhrz22muZlUv+/Od46/hx4wp5OGRpzpw5ahQAQA4EKQA+X7t27R+nT9/XJ5cvWLDgmalT43eE7a3bGWe0KCur3VByU8ggtXv37jmzZy9etOizzz7be+vGDRuenjw5my+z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8MiR0bJ77r67INNBozX2lI49PXmyN6IC0FiCFABBEKQoOo9PmHDzTTdFVz777LOj2rWLnpD/x113xZteXbJk8eLFe9/l0osvjpa9/NJLBR0UspPDKR3ZunVr544dbx88uHCDAlASBCkAgiBIURQ++OCD+HvEXnnllYt79858p9jlffpEz97POvPM6PqHH3542Q9+sGvXrjr33b59e9sjjujQvr23NRGOppzSkZqamqv79v3Jtdfu2bOnkGMDUAIEKQCCIEgRvsWLFrU6/PCj2rWLnoF3O+OM9evXZzaNGT06fotTtOnss86qWrFi77vPfOGFeEEBR4aGNPGUjtz1q19ddeWVGisAORCkAAiCIEX43nj99fgpeqfjj4+u194UPZOP3+LUvm3bFxcurPfuP7/ttmjBYxMmFGRY2L8mntJjx4y56sord+/eXZBhASg1ghQAQRCkKApr16594U9/2rx5896b3nnnnalTpmyo9RqTOspPOy16er9mzZrmHBAaJ+dT+neTJl3dt68aBUDOBCkAgiBIUdpWr17doqys/LTTkh4E8mDas89e86Mf1a5Ru3btWr/vGgsAexOkAAiCIEVpe3T8+BZlZT+/7bakB4GmmjN7dr8f/7h2jdqzZ8+QO+5YtmxZglMBUHQEKQCCIEhR2i7p3btFWdnUKVOSHgSaZNHLL7dr0+bbp59+9llnxZfu3bodd/TR0ZWkRwOgyAhSAARBkKIkrXv33WEPPdTn+9+PPzo6ujJ+3Lh169YlPRfkIjp1Oxx5ZHwy17lUjBmT9HQAFBlBCoAgCFIAAJAeghQAQRCkAAAgPQQpAIIgSAEAQHoIUgAEQZACAID0EKQACIIgBQAA6SFIARAEQQoAANJDkAIgCIIUAACkhyAFQBAEKQAASA9BCoAgCFIAAJAeghQAQRCkAAAgPQQpAIIgSAEAQHoIUgAEQZACAID0EKQACIIgBQAA6SFIARAEQQoAANJDkAIgCIIUAACkhyAFQBAEKQAASA9BCoAg3HnnnQcccMDo0aOTHgQAAGh2ghQAQdi+ffuMGTN2796d9CAAAECzE6QAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICCEqQAAAAAKChBCgAAAICC+n9FLeKNcGBsogAAAABJRU5ErkJggg==)

> <span style="color:#7f8c8d">*（图中各标注 $\;f(x_1), x_1, x_2, f(x_2)\;$ 分别为横纵坐标轴上的相应点，以及过原点直线 $g(x)=x$ 上的对应取值。）*</span>


<span style="color:#2471a3;font-weight:bold;">[theorem]</span> **定理 13.75（Banach 定理）**：<span style="color:#c0392b">定义在 complete metric space（完备度量空间） $(X, d)$ 上的 contraction map（压缩映射） $A$ 有唯一的一个 fixed point（不动点）。</span>

注意到，在定理 13.75 中， contraction map（压缩映射）满足 $\alpha < 1$ 这一事实在证明中起着本质作用 essential role。

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）：</span> Banach fixed-point theorem（不动点定理）是二十世纪分析学里被反复套用的工具之一，通常追溯到他 1920 年的博士论文，核心结果 1922 年发表于《Fundamenta Mathematicae》。先回顾定义：度量空间（metric space） $(X,d)$ 上的映射 $A:X\to X$ 若存在常数 $\alpha\in(0,1)$ 使 $d(A(x),A(y))\le\alpha d(x,y)$ 对一切 $x,y$ 成立，就称为 contraction map（压缩映射）；满足 $A(x)=x$ 的点称为 fixed point（不动点）。注意 $\alpha$ 必须严格小于 $1$：TBB 例 13.74 的 $f(x)=x+1/x$ 在 $[2,\infty)$ 上每两点都被拉近（$0\lt f'<1$），却不是 contraction map（压缩映射），也没有 fixed point（不动点），这正说明“严格收缩因子”是定理的心脏。  证明可凝成一个两层模板。第一层构造候选：任取 $x_0\in X$，反复迭代得 $x_n=A^n(x_0)$。第二层证 Cauchy sequence（Cauchy 列）：对 $n\le m$，先用压缩不等式 (9) 写出 $d(x_n,x_m)=d(A^n(x_0),A^n(x_{m-n}))\le\alpha^n d(x_0,x_{m-n})$；再用 triangle inequality（三角不等式）把末项拆成 $d(x_0,x_1)+\cdots+d(x_{m-n-1},x_{m-n})$，逐项套 (9) 得 $d(x_0,x_{m-n})\le d(x_0,x_1)(1+\alpha+\cdots+\alpha^{m-n-1})$。有限几何级数（geometric series）部分和不超过无限级数 $\sum_{k=0}^{\infty}\alpha^k=1/(1-\alpha)$，于是 $d(x_n,x_m)\le\alpha^n d(x_0,x_1)/(1-\alpha)$。因 $\alpha^n\to0$，任给 $\varepsilon>0$ 取 $N$ 使 $\alpha^N d(x_0,x_1)<\varepsilon(1-\alpha)$，即得 Cauchy 条件。第三层由完备性（completeness）落地：$X$ 完备保证 $x_n\to x\in X$， contraction map（压缩映射）必连续，对 $x_{n+1}=A(x_n)$ 两边取极限得 $x=A(x)$。唯一性来自引理 13.72：若 $A(x)=x$、$A(y)=y$，则 $d(x,y)\le\alpha d(x,y)$，$\alpha<1$ 迫使 $x=y$。合起来就是 TBB 的 Theorem 13.75（Banach）。前提缺一不可：不完备时 $A(x)=x/2$ 在 $(0,1]$ 上是 contraction map（压缩映射）却无 fixed point（不动点）；把压缩换成 identity map（恒等映射）， fixed point（不动点）可以有无穷多个，唯一性随之失效。  这个证明同时给出误差估计：把 $m$ 取极限得 $d(x_n,x)\le\alpha^n d(x_0,x_1)/(1-\alpha)$，即 successive approximations（逐次逼近）按几何速率收敛，这也是数值上实用的停机判据。应用时最常见的验证手段是第 5 章的 mean value theorem（微分中值定理）：若 $A$ 可微且 $|A'|\le\alpha<1$ 恒成立，则中值定理直接给出压缩条件。TBB 例 13.76 解 $\cos x=x$ 时，$|\cos'|=|\sin|$ 在 $[1/2,1]$ 上最大为 $\sin 1<1$，故 $\cos$ 在该区间是 contraction map（压缩映射）（习题 13.9.3 还提醒它在 $[0,\pi]$ 上不是）；用计算器反复按 cos 键，数字迅速逼近 $0.73908513$，读者不妨亲手试。  这条线索与本书前后章节同源。第 2 章 Sequences 引入Example 2.34（迭代与几何级数部分和），第 3 章 Infinite Sums 的几何级数正是分母 $1-\alpha$ 的来源；第 5 章连续函数那套 fixed point（不动点）结论（习题 5.8.6：$f:[a,b]\to[a,b]$ 连续必有不动点）只保证存在、不给唯一性与收敛速度，Banach 定理用更强的压缩假设换来了三者；第 9 章 uniform convergence（一致收敛）在此现身——$C[a,b]$ 配 sup 度量后， successive approximation（逐次逼近）的收敛正是函数列的 uniform convergence（一致收敛），Picard Theorem 13.86（定理）对 $y'=f(x,y)$ 构造积分算子 $(\mathcal A\varphi)(x)=y_0+\int_{x_0}^x f(t,\varphi(t))\,dt$，验证它是 contraction map（压缩映射）便得 initial value problem（初值问题）局部唯一解；数值分析课程里的 fixed point（不动点）迭代与 Newton 法也是同一套路：把解方程 $A(x)=x$ 变成迭代、误差按几何速率收缩。Banach（1892–1945）是 functional analysis（泛函分析）的奠基人之一，Banach space（巴拿赫空间）即以他命名；定理因此成为从 ODE（常微分方程）到数值分析的广谱工具。

---


> <span style="color:#7f8c8d;">TBB §13.9, p.584</span>

<span style="color:#2471a3;font-weight:bold;">[proof]</span> **证明**：我们从空间中任意一点 $x_0$ 出发并对该函数做迭代，从而获得 $A$ 的 fixed point（不动点）。令 $x_0 \in X$。令 $x_1 = A(x_0)$，$x_2 = A(x_1) = A^2(x_0)$，一般而言，

```math
x_n = A(x_{n-1}) = A^n(x_0) \qquad (n = 1, 2, \ldots)
```

这里我们采用了惯常记号 $A^{n+1}(x) = A(A^n(x))$。

我们要证明序列 $\{x_n\}$ 是一个 Cauchy 序列。设 $n \le m$。那么，利用不等式 (9)，我们得到

```math
d(x_n, x_m) = d(A^n(x_0), A^m(x_0))
= d\bigl(A^n(x_0), A^n(A^{m-n}(x_0))\bigr) \le \alpha^n\, d(x_0, x_{m-n}).
```

我们可以借助 triangle inequality（三角不等式）与不等式 (9) 来估计后面这一项：

```math
d(x_0, x_{m-n}) \le d(x_0, x_1) + d(x_1, x_2) + \cdots + d(x_{m-n-1}, x_{m-n})
```

```math
\le d(x_0, x_1)\,\bigl[\, 1 + \alpha + \alpha^2 + \cdots + \alpha^{\,m-n-1} \bigr]
```

```math
\le \frac{d(x_0, x_1)}{1 - \alpha}.
```

令 $\varepsilon > 0$。选取 $N$ 使得

```math
\alpha^N\, d(x_0, x_1) < \varepsilon\,(1 - \alpha).
```

那么，当 $m \ge n \ge N$ 时，从这些不等式可得

```math
d(x_n, x_m) \le \frac{\alpha^n\, d(x_0, x_1)}{1 - \alpha} < \varepsilon
```

> <span style="color:#7f8c8d;">TBB §13.9, p.584</span>