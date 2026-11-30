# <span style="color:#c0392b">TBB《Elementary Real Analysis》· Chapter 3 尾（§3.11）+ Chapter 4: Sets of Real Numbers + Chapter 5 开头（§5.1）双语精译</span>

> <span style="color:#7f8c8d;">源文件：TBB-AllChapters-Portrait_part004_p151-200.pdf（书页 135–184）| 本文件覆盖 §3.11（Infinite Products，无穷乘积）正文、Chapter 4（Sets of Real Numbers，实数集合）正文、Chapter 5 开头（§5.1 Introduction to Limits，极限导论）正文 | 习题区（Exercises / Challenging Problems / NOTES）保持英文原文，未收录</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">3.11 Infinite Products（无穷乘积）</span>

<!-- page 151: 书页 135, §3.11 Infinite Products（无穷乘积） -->
> <span style="color:#7f8c8d;"> p 135 ｜ §3.11 Infinite Products（无穷乘积）</span>

> <span style="color:#7f8c8d;">TBB §3.10–3.11, p.135 —— 本页含 §3.10 收尾正文与习题区，以及 §3.11 的标题与引言</span>

<span style="color:#2471a3;">**[paragraph]**</span> 我们研究普通级数（ordinary series）的经验表明：如果被求和的数全部非负，那么前面讨论的所有这些求和方法都应产生相同的和；但如果要求我们把正数、负数一并相加，就很可能浮现出微妙的差异。

<span style="color:#2471a3;">**[paragraph]**</span> 习题中有若干问题可以研习，以便体会这一类理论的风貌。在你目前的学习阶段，重要的是把握住这样一个事实：这类问题确实会出现。日后当你发现自己需要运用这类和的时候，你可以发展出所需的理论；而发展那一理论所需要的工具，恰恰就是本章迄今已经研究过的内容。

---

> <span style="color:#7f8c8d;">习题区（Exercises，书页 p.135）：习题 3.10.1–3.10.6 按约定保留英文原文，不收录。</span>

---

> <span style="color:#7f8c8d;">原文标注：本节为提高部分（Enrichment section），可以省略（May be omitted）。</span>

<span style="color:#2471a3;">**[paragraph]**</span> 在本章中，我们已经相当深入地研究了无穷和（infinite sums）。无穷乘积（infinite products）也有一门类似的理论，它与无穷和的理论有着许多共同之处。在本节中，我们将简要地叙述这一理论：一方面是为了形成对比，另一方面也是为了引入这个重要的主题。

---


<!-- page 152: 书页 136, §3.11 Infinite Products（无穷乘积） -->
> <span style="color:#7f8c8d;"> p 136 ｜ §3.11 Infinite Products（无穷乘积）</span>

> <span style="color:#7f8c8d;">TBB §3.11, p.136</span>

<span style="color:#2471a3;">**[paragraph]**</span> 与无穷和（infinite sum）的概念

```math
\sum_{n=1}^{\infty} a_n = a_1 + a_2 + a_3 + a_4 + \cdots
```

相类似，无穷乘积（infinite product）的概念

```math
\prod_{n=1}^{\infty} p_n = p_1 \times p_2 \times p_3 \times p_4 \times \cdots
```

有着几乎完全相同的定义。

<span style="color:#2471a3;">**[paragraph]**</span> 与前者相应的"部分和"（partial sums）概念，在后者中对应的将是"部分积"（partial products）的概念。

---

<span style="color:#2471a3;">**[paragraph]**</span> 无穷级数（infinite series）的主要应用，在于把函数表示为级数（series representations of functions）。无穷乘积的主要应用也完全相同。因此，举例来说，在更进阶的材料中，我们会发现 sin 函数既可以表示为无穷级数

```math
\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \cdots
```

也可以表示为无穷乘积

```math
\sin x = \left(1 - \frac{x^2}{\pi^2}\right)\left(1 - \frac{x^2}{4\pi^2}\right)\left(1 - \frac{x^2}{9\pi^2}\right)\left(1 - \frac{x^2}{16\pi^2}\right)\cdots .
```

---

> <span style="color:#1e8449;">**[note] Note（译者注）——历史与前沿：Euler 的胆识与 Weierstrass 的补救**</span> TBB 此处引用的 $\sin x$ 乘积公式是 Euler 于 **1735 年**发现的——同年他用它解决了著名的 Basel 问题（$\sum 1/n^2 = \pi^2/6$）。Euler 的推理大胆得令人瞠目：他把 $\sin x$ 当作一个"无穷次多项式"，找出它的全部根 $x = 0, \pm\pi, \pm 2\pi, \ldots$，然后像分解有限多项式一样写成 $\sin x = x\prod_{n=1}^{\infty}(1 - x^2/(n^2\pi^2))$。但这里面有一个巨大的逻辑漏洞——你怎么知道没有别的"因子"（比如 $e^{g(x)}$）乘上去后不改变根却改变函数值？Euler 自己也意识到了这个问题，1741 年给出了另一条途径验证。严格证明等了**整整一百年**，直到 **Karl Weierstrass**（1815–1897）发展出**Weierstrass 因式分解定理**（Weierstrass factorization theorem），才在复分析框架下为这类无穷乘积分解提供了坚实的理论基础。这条定理的思想与你学过的"多项式由其根确定（不计常数倍）"——即 6.042J 离散数学中的因式定理（Factor Theorem：若 $p(a)=0$，则 $(x-a)$ 整除 $p(x)$）——一脉相承——只是把有限个根推广到无穷，而无穷带来的"收敛控制"正是整个 §3.11 的主题。

---

<span style="color:#2471a3;">**[paragraph]**</span> 我们理论最显而易见的出发点，是把无穷乘积定义为部分积序列的极限，这与把无穷和定义为部分和序列的极限的方式完全一致。但乘积与和在一个重要方面表现不同：数字零扮演着特殊的角色。这正是我们现在给出的定义不同于"直接把无穷乘积定义为部分积极限"这一朴素想法的原因。我们的目标，是让无穷乘积的定义满足：乘积为零当且仅当其中一个因子（factor）为零——正如有限乘积的情形那样。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**定义 3.61（Definition 3.61）：** 设 $\{b_k\}$ 为一个实数序列（sequence of real numbers）。若存在整数 $N$，使得对所有 $k > N$ 都有 $b_k \ne 0$，并且极限</span>

```math
\lim_{M \to \infty} \prod_{k=N+1}^{M} b_k
```

<span style="color:#00838f">存在且不为零，则称无穷乘积</span>

```math
\prod_{k=1}^{\infty} b_k
```

<span style="color:#00838f">收敛（converges）。对于该无穷乘积的值，我们取</span>

```math
\prod_{k=1}^{\infty} b_k = b_1 \times b_2 \times \cdots \times b_N \times \lim_{M \to \infty} \prod_{k=N+1}^{M} b_k .
```

---

<span style="color:#2471a3;">**[paragraph]**</span> 这一定义向我们保证：因子之积可以为零，当且仅当其中一个因子为零。有限乘积正是如此，而我们不愿失去这一性质。


---


> <span style="color:#1e8449;">**[note] Note（译者注）——第一性原理：为什么要"切掉前面的零因子"？**</span> 定义 3.61 最不直观之处是它不直接从 $k=1$ 取部分积极限，而是先找一个 $N$，使得 $k>N$ 时所有 $b_k \neq 0$，然后只对尾巴取极限。这背后的驱动力来自一个简单的愿望：我们希望无穷乘积保持有限乘积的零乘性质——乘积为零**当且仅当**某个因子为零。如果直接用 $\lim_{M\to\infty}\prod_{k=1}^{M} b_k$ 定义，那么 $\prod_{k=1}^{\infty} \frac{1}{2} = 0$（因为部分积 $\frac{1}{2^M} \to 0$），但没有任何因子是零！这与有限乘积的直觉剧烈冲突。于是定义采取了一个务实的策略：允许有限个零因子"先斩后奏"——把它们乘到前面，然后要求剩下的无穷尾巴收敛到一个**非零**极限。这本质上是一种"规范化"（normalization）操作：你要么有有限个零（乘积为零），要么尾巴趋向 1（乘积非零）。这种处理零的谨慎态度在分析学中反复出现——可以对比 CSAPP 中 IEEE 754 对 +0/−0、NaN、非规格化数的精细分类：零在连续世界中从来不是简单的"没有"，而是需要特殊编码的边界情形。

---


<!-- page 153: 书页 137, §3.11 Infinite Products（无穷乘积） -->
> <span style="color:#7f8c8d;"> p 137 ｜ §3.11 Infinite Products（无穷乘积）</span>

> <span style="color:#7f8c8d;">TBB §3.11, p.137</span>

### <span style="color:#2471a3;">**[theorem]**</span><span style="color:#c0392b">Theorem 3.62（定理 3.62）</span>

一个收敛乘积（convergent product）

```math
\prod_{k=1}^{\infty} b_k = 0
```

当且仅当其中一个因子（factor）为零。

<span style="color:#2471a3;">**[proof]**</span> **Proof（证明）**（虚化显示）:

> 这一点已经内置于定义之中，正是该定义的一个特性。$\square$

---

我们预期无穷乘积（infinite product）的理论会以与无穷级数（infinite series）理论非常相似的方式发展。我们知道，级数 $\sum_{k=1}^{n} a_k$ 收敛的必要条件是 $a_k \to 0$。自然地，乘积的类比要求各项趋于 $1$。

---

### <span style="color:#2471a3;">**[theorem]**</span><span style="color:#c0392b">Theorem 3.63（定理 3.63）</span>

一个收敛的乘积

```math
\prod_{k=1}^{\infty} b_k
```

当 $k \to \infty$ 时必然有 $b_k \to 1$。

<span style="color:#2471a3;">**[proof]**</span> **Proof（证明）**（虚化显示）:

> 这同样是定义的一个特性；如果我们没有以这种方式处理零，这个特性就不可能成立。选取 $N$，使得当 $k > N$ 时没有一个因子 $b_k$ 为零。于是
>
> ```math
> b_n = \lim_{n \to \infty} \frac{\prod_{k=N+1}^{n} b_k}{\prod_{k=N+1}^{n-1} b_k} = 1
> ```
>
> 如所需。$\square$

---

作为这条定理的一个结果，惯例是把所有无穷乘积都写成特殊形式

```math
\prod_{k=1}^{\infty}(1 + a_k)
```

并且记住：在收敛乘积中，当 $k \to \infty$ 时项（terms）$a_k \to 0$。此外，我们关于零的假设允许 $a_k = -1$ 只对有限多个 $k$ 成立。表达式 $(1 + a_k)$ 被称为乘积的 factor（因子），而 $a_k$ 本身被称为 term（项）。

---

与级数之间会出现紧密的联系，因为这两个对象

```math
\sum_{k=1}^{\infty} a_k , \quad \prod_{k=1}^{\infty}(1 + a_k) ,
```

即级数与乘积，具有非常相似的行为。

---

### <span style="color:#2471a3;">**[theorem]**</span><span style="color:#c0392b">Theorem 3.64（定理 3.64）</span>

若所有项 $a_k$ 均为正，则乘积

```math
\prod_{k=1}^{\infty}(1 + a_k)
```

收敛当且仅当级数 $\sum_{k=1}^{\infty} a_k$ 收敛。

<span style="color:#2471a3;">**[proof]**</span> **Proof（证明）**（虚化显示）:

> 这里我们使用贯穿本章大部分内容的常用准则：一个单调（monotonic）数列收敛当且仅当它有界（bounded）。
>
> <span style="color:#7f8c8d;">（本证明的论证续于下页 p.138。）</span>

---


<!-- page 154: 书页 138, §3.11 Infinite Products（无穷乘积） -->
> <span style="color:#7f8c8d;"> p 138 ｜ §3.11 Infinite Products（无穷乘积）</span>

> <span style="color:#7f8c8d;">TBB §3.11, p.138</span>

<span style="color:#2471a3;">**[proof]**</span> **Proof（证明，续）**（虚化显示）:

> 注意
>
> ```math
> a_1 + a_2 + a_3 + \cdots + a_n \le (1 + a_1)(1 + a_2)(1 + a_3) \times \cdots \times (1 + a_n)
> ```
>
> 于是乘积的收敛性给出了级数的 partial sums（部分和）的一个 upper bound（上界）。由此推出：若乘积收敛，则级数也必然收敛。
>
> 在另一个方向上，我们有
>
> ```math
> (1 + a_1)(1 + a_2)(1 + a_3) \times \cdots \times (1 + a_n) \le e^{a_1 + a_2 + a_3 + \cdots + a_n}
> ```
>
> 于是级数的收敛性给出了无穷乘积的 partial products（部分积）的一个上界。由此推出：若级数收敛，则乘积也必然收敛。$\square$


---


> <span style="color:#1e8449;">**[note] Note（译者注）——证明策略模板：单调有界 + 双向不等式夹逼**</span> Theorem 3.64 的证明值得作为一个**可复用模板**来记忆。它面临的问题是"乘积收敛 $\iff$ 级数收敛"，但直接比较 $\prod(1+a_k)$ 和 $\sum a_k$ 是困难的，因为它们不是同一种运算。策略分两步：（1）乘积 $\to$ 级数方向：利用展开式 $(1+a_1)(1+a_2)\cdots(1+a_n) \ge 1 + a_1 + a_2 + \cdots + a_n$（想象你把乘积全部展开，只保留前 $n$ 个一阶项），于是乘积的部分积有界 $\implies$ 部分和有界，再用 §3 的单调有界准则。（2）级数 $\to$ 乘积方向：利用不等式 $1+x \le e^x$（对所有实数 $x$ 成立），于是 $\prod(1+a_k) \le \exp(\sum a_k)$，级数收敛 $\implies$ 部分积有上界。我把这个模板命名为**"指数上界不等式桥梁"**——$1+x \le e^x$ 是把乘法转化为加法的关键媒介，本质上是因为指数函数把加法变成了乘法：$e^{a+b}=e^a e^b$。这条不等式也是算法分析中常用的放缩工具（例如在 CLRS 附录 A 中用来证明 $(1+1/n)^n < e$，从而推出 $(1+1/n)^n = O(1)$），将来在概率论中还会反复出现。

---

### <span style="color:#2471a3;">**[exercises]**</span><span style="color:#c0392b">3.11 Exercises（习题）</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.138，习题 3.11.1–3.11.7），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">3.12 Challenging Problems for Chapter 3（第 3 章挑战性问题）</span>

<!-- page 155: 书页 139, §3.12 Challenging Problems for Chapter 3（第 3 章挑战性问题）, Problems -->
> <span style="color:#7f8c8d;"> p 139 ｜ §3.12 Challenging Problems for Chapter 3（第 3 章挑战性问题）, Problems</span>

> <span style="color:#7f8c8d;">本页为习题区（Challenging Problems 区，书页 p.139），按约定保留英文原文，不收录。</span>

---


<!-- page 156: 书页 140, §3.12 Challenging Problems for Chapter 3（第 3 章挑战性问题）, Problems -->
> <span style="color:#7f8c8d;"> p 140 ｜ §3.12 Challenging Problems for Chapter 3（第 3 章挑战性问题）, Problems</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.140），按约定保留英文原文，不收录。</span>

---

<!-- page 157: 书页 141, §3.12 Challenging Problems for Chapter 3（第 3 章挑战性问题）, Problems -->
> <span style="color:#7f8c8d;"> p 141 ｜ §3.12 Challenging Problems for Chapter 3（第 3 章挑战性问题）, Problems</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.141，§3.12 Challenging Problems for Chapter 3 习题 3.12.5(h)(i)(j)–3.12.9），按约定保留英文原文，不收录。</span>

---

<!-- page 158: 书页 142, §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释） -->
> <span style="color:#7f8c8d;"> p 142 ｜ §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释）</span>

> <span style="color:#7f8c8d;">本页为答案区（NOTES 区，书页 p.142，习题 3.12.10–3.12.15 及 Notes 36），按约定保留英文原文，不收录。</span>

---

<!-- page 159: 书页 143, §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释） -->
> <span style="color:#7f8c8d;"> p 143 ｜ §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释）</span>

> <span style="color:#7f8c8d;">本页为 NOTES（答案区，书页 p.143），按约定跳过，不收录。</span>

---

<!-- page 160: 书页 144, §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释） -->
> <span style="color:#7f8c8d;"> p 144 ｜ §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释）</span>

> <span style="color:#7f8c8d;">本页为 NOTES（答案区，书页 p.144），按约定跳过，不收录。</span>

---

<!-- page 161: 书页 145, §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释） -->
> <span style="color:#7f8c8d;"> p 145 ｜ §3.12 Challenging Problems for Chapter 3, Notes（第 3 章注释）</span>

> <span style="color:#7f8c8d;">本页为答案区（NOTES 区，书页 p.145），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">Chapter 4 Sets of Real Numbers（实数集合）</span>

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.1 Introduction（引言）</span>

<!-- page 162: 书页 146, §4.1 Introduction（引言） -->
> <span style="color:#7f8c8d;"> p 146 ｜ §4.1 Introduction（引言）</span>

> <span style="color:#7f8c8d;">TBB §4.1, p.146</span>

现代集合论（set theory）以及它为数学打开的新天地，其起源正是分析学（analysis）中的一个问题。

1870 年，年轻的 Georg Cantor（格奥尔格·康托尔）开始着手攻克一个由他的资深同事 Edward Heine（爱德华·海涅）交给他的问题，两人在同一所大学任教。

（我们将会看到，海涅在本章的一些思想中同样扮演着关键角色。）

这个问题是要判断：方程

```math
\frac{1}{2}a_0 + \sum_{k=1}^{\infty}(a_k\cos kx + b_k\sin kx) = 0 \tag{1}
```

是否必然蕴含该级数的所有系数，即 $\{a_k\}$ 与 $\{b_k\}$，全部为零。

康托尔用他那个时代的方法解决了这一问题。

这是一项不错的成就，但并非后来使他成名的那项成就。

他接下来所做的，是像任何优秀数学家都会做的那样，追问他的结果能否被推广。

假设级数 (1) 对所有 $x$ 都收敛到零，但 $x$ 属于某个给定集合 $E$ 的情形可能除外。

如果这个集合 $E$ 非常小，那么或许级数的系数也就必须全部为零。

这些例外集（exceptional sets，如今称为 sets of uniqueness（唯一性集））的性质，需要一套全新的语言和技术来描述。

此前，已有不少作者需要一种语言来刻画在各种问题中出现的集合。

当时可用的工具十分有限，人们能够举出的有意思的集合例子也寥寥无几。

康托尔超越了这些局限，引入了一整套如今对分析学来说不可或缺的新思想。

在本章中，我们将遇到许多源自那个时期的概念：聚点（accumulation points）、导集（derived sets）、可数集（countable sets）、稠密集（dense sets）与无处稠密集（nowhere dense sets）。

顺便一提，康托尔始终没有完成他描述唯一性集的那个问题，因为新集合论的发展更为重要，耗尽了他的精力。

事实上，尽管关于唯一性集性质的许多有趣信息已经被发现，但这个问题至今仍未解决。

康托尔开创的集合论已被证明是整个数学的基础。

很快，当时最杰出的分析学家们就开始将他的思想应用于函数论，而时至今日，这些内容对于理解该学科已是必不可少。

本章包含最基本的材料。

在第 6 章中，我们将需要一些更进一步的概念。


---


> <span style="color:#1e8449;">**[note] Note（译者注）——历史与人物：一个悬赏问题如何意外诞生了整个集合论**</span> 1870 年，**Georg Cantor**（1845–1918，时年 25 岁）在哈勒大学（University of Halle）受资深同事 **Eduard Heine**（1821–1881）之托，研究三角级数唯一性问题：如果 $\frac{1}{2}a_0 + \sum (a_k\cos kx + b_k\sin kx) = 0$ 对所有 $x$ 成立，是否必然推出所有系数为零？Cantor 用当时的标准方法漂亮地解决了原问题，但他没有停下——他追问：如果等式只在"几乎所有" $x$ 处成立，结论是否仍然成立？例外点构成的集合 $E$ 如果"足够小"，系数是否仍然必须全为零？为了刻画什么样的集合算"足够小"，Cantor 被迫发明了一整套新语言：**聚点**（accumulation points）、**导集**（derived sets，对集合反复取聚点的操作）、**可数集**（countable sets）……这些概念最终催生了现代集合论。讽刺的是，Cantor 始终没有完成对"唯一性集"的完整分类——集合论本身变得比原问题更重要，耗尽了他后半生的精力。事实上，**三角级数唯一性集的完整刻画至今仍是开问题**。Cantor 在 1874 年发表了集合论的第一篇论文（证明代数数可数而实数不可数），比 Cantor 提出超限数（transfinite numbers）的 1883 年早了近十年。值得注意的是，Heine 本人也以"Heine-Borel 定理"（§4.5 将出现）和"一致连续性"（uniform continuity，Heine 1872 年给出证明）在分析学史上留名。

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.2 Points（点）</span>

<!-- page 163: 书页 147, §4.2 Points（点） -->
> <span style="color:#7f8c8d;"> p 147 ｜ §4.2 Points（点）</span>

> <span style="color:#7f8c8d;">TBB §4.2, p.147</span>

---

在分析学（analysis）的研究中，我们常常需要一种能够描述点集（set of points）以及属于这些集合的点的语言。这种语言直到十九世纪晚期才发展起来，而早期的数学家们在理解某些问题时所遭遇的困难，正是源于此。

---

例如，考虑方程

```math
f(x) = 0
```

的解集，其中 $f$ 是某个性质良好（well-behaved）的函数。在最简单的情形下（例如 $f$ 是多项式函数），解集可以是空集，也可以是有限个点，这里并不存在任何困难。但在更一般的情形中，解集可能确实极其复杂。它可能含有"孤立的"点，可能含有成簇出现的点，也可能包含区间，或者仅仅是区间的片段。可以看到，我们甚至连描述这些可能情形的词汇都没有。

---

本节中的各种思想全都具有很强的几何性。请试着在脑海中画出描绘所有这些思想的图像，以加深对定义的理解。定义本身应当记住，但若没有相应的图像作辅助，它们也许很难记忆。

---

最简单的集合类型就是区间（interval）。我们把

```math
[a, b] = \{x : a \le x \le b\}
```

称为闭区间（closed interval），把

```math
(a, b) = \{x : a < x < b\}
```

称为开区间（open interval）。我们经常考虑的其它集合有自然数集 $\mathbb{N}$、有理数集 $\mathbb{Q}$ 以及全体实数集 $\mathbb{R}$。画图时请使用这些集合，也可以使用以多种方式将它们组合而得到的集合。

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.2.1 Interior Points（内点）</span>

开区间 $I = (a, b)$ 内的每一点都具有这样的特征：存在一个以该点为中心、且完全位于 $I$ 内部的更小开区间。于是，若 $x \in (a, b)$，则对任何足够小的正数 $c$，都有

```math
(x - c, x + c) \subset (a, b).
```

事实上，验证这一点的算术运算非常简单（而且画一张图就一目了然了）。令 $c$ 为小于 $x$ 到 $a$ 或 $b$ 的最短距离的任何正数，那么 $(x - c, x + c) \subset (a, b)$。（参见图 4.1。）

```
    a         x−c        x        x+c        b
    |----------|---------|---------|----------|
```

<span style="color:#2471a3;">**[figure]**</span> **Figure 4.1（图 4.1）**：区间 $(a, b)$ 内的每一点都是内点（interior point）。

---


<!-- page 164: 书页 148, §4.2 Points（点） -->
> <span style="color:#7f8c8d;"> p 148 ｜ §4.2 Points（点）</span>

> <span style="color:#7f8c8d;">TBB §4.2, p.148</span>

---

> [note] 原文注意（Note）:
>
> 我们常常使用如下形象的语言。包含点 $x$ 的开区间称为 $x$ 的一个邻域（neighborhood）。于是，$(a, b)$ 中的每一点都拥有一个完全位于集合 $I$ 内部的邻域，实际上拥有许多这样的邻域。有时点 $x$ 本身被从邻域中排除出去：若 $x$ 属于区间 $(c, d)$，我们称 $(c, d)$ 为 $x$ 的一个邻域，并称集合 $(c, d) \setminus \{x\}$ 为去心邻域（deleted neighborhood）。它就是把点 $x$ 移去之后所得的区间。

---

我们可以区分仅仅属于某个集合的点与更深层地位于集合内部的点。用来传达这种"内部"意象而选定的词就是 interior（内部）。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#c0392b">Definition 4.1: Interior Point（内点）</span>

<span style="color:#00838f">设 $E$ 是一个实数集合。若存在某个区间 $(x - c, x + c) \subset E$，则称属于 $E$ 的任何点 $x$ 为 $E$ 的一个内点（interior point）。</span>

---

因此，集合 $E$ 的一个内点并不仅仅是属于 $E$；可以说，它深处于集合内部，与不属于 $E$ 的每一个点都相距至少 $c$ 的正距离。


---


> <span style="color:#1e8449;">**[note] Note（译者注）——跨课程连接：从"存在一个小区间"到浮点表示的机器精度**</span> 内点的定义——"存在一个以该点为中心的开区间完全包含在集合内"——表面上只是几何直觉的形式化，但它的结构和你已经在 CSAPP §2.4 中见过的浮点数系统有深层对应。IEEE 754 浮点数的关键限制是：每个浮点数 $x$ 有一个"邻域" $[x-\varepsilon\cdot|x|, x+\varepsilon\cdot|x|]$（其中 $\varepsilon$ 是机器精度，单精度约 $10^{-7}$），这个邻域内的所有实数都被"舍入"到同一个浮点表示。如果把这个邻域类比为内点定义中的 $(x-c, x+c)$，那么以下事实就变得清晰了：浮点数的全体（作为一个有限离散集合）中**没有任何点是 $\mathbb{R}$ 的内点**——因为任何开区间都包含不可数无穷多实数，而浮点数只有有限个。更精确地说，浮点数集在 $\mathbb{R}$ 中是处处不稠密（nowhere dense）的（§4.5 将学）。这个观察对数值计算的启示是：任何依赖"连续性"的算法（如牛顿法求根、梯度下降）在浮点实现中都只是在一个离散格点上跳跃，收敛性分析必须考虑机器精度下的"伪收敛"——这正是数值计算稳定性分析（numerical stability）的核心关切。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">Example 4.2</span>

只要画出一张图，下面的例子就一目了然。

1. 开区间 $(a, b)$ 的每一点 $x$ 都是内点。
2. 闭区间 $[a, b]$ 除两个端点 $a$ 和 $b$ 外的每一点 $x$ 都是内点。
3. 自然数集 $\mathbb{N}$ 根本没有内点。
4. $\mathbb{R}$ 的每一点都是内点。
5. 有理数集 $\mathbb{Q}$ 没有任何点是内点。[这是因为任何区间 $(x - c, x + c)$ 必然同时含有有理数和无理数，因此永远不可能成为 $\mathbb{Q}$ 的子集。]

在每种情形中，我们都应当尝试在集合内部找到区间 $(x - c, x + c)$，或者解释为什么不可能存在这样的区间。

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.2.2 Isolated Points（孤立点）</span>

我们所考虑的大多数集合都会有无限多个点。当然，任何区间 $(a, b)$ 或 $[a, b]$ 都有无限多个点。自然数集 $\mathbb{N}$ 也有无限多个点，但当我们仔细观察其中任何一个点时，会看到每个点都是孤零零的，与集合中的其它每个点都相隔一定距离。我们把这样的点称为该集合的孤立点（isolated point）。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#c0392b">Definition 4.3: Isolated Point（孤立点）</span>

<span style="color:#00838f">设 $E$ 是一个实数集合。若对某个区间 $(x - c, x + c)$，有 $(x - c, x + c) \cap E = \{x\}$，则称属于 $E$ 的任何点 $x$ 为 $E$ 的一个孤立点（isolated point）。</span>

---

<!-- page 165: 书页 149, §4.2 Points（点） -->
> <span style="color:#7f8c8d;"> p 149 ｜ §4.2 Points（点）</span>

> <span style="color:#7f8c8d;">TBB §4.2.2, p.149</span>

因此，集合 $E$ 的一个孤立点（isolated point）虽然在 $E$ 中，但在 $E$ 中却没有距离很近的邻居。它与 $E$ 中任何其他点的距离都至少为某个正数 $c$。


---


> <span style="color:#1e8449;">**[note] Note（译者注）——第一性原理：孤立点是连接离散数学与连续分析的桥梁**</span> 孤立点的定义"存在一个去心邻域与集合无交"恰好刻画了"离散"的本质：一个点在集合中没有"无限逼近"的邻居，它孤零零地站在那里。在 6.042J 离散数学中，你处理的对象——自然数、有限图、布尔代数——本质上都只由孤立点构成（在通常的实数拓扑下）。而实分析（TBB §2–§3）的核心对象——极限、连续性、导数——则完全依赖**非孤立**点（聚点）的存在。因此，一个集合中既有孤立点又有聚点（例如 $E = \{1/n : n \in \mathbb{N}\} \cup \{0\}$），就可以看作"离散结构嵌入连续统"的最小模型：每个 $1/n$ 是孤立的（离散部分），而 $0$ 是唯一的聚点（连续部分的种子）。这种混合结构在应用数学中无处不在：信号处理中的采样点（孤立）与连续信号（聚点处定义）；CSAPP §6 存储器层次中的缓存行（离散的 64 字节块）与虚拟地址空间（连续的）；CLRS 中的离散决策树与连续优化曲面。学会在这两种模式间切换，是智能科学专业的基本功。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">Example 4.4</span>

与前面一样，只要画出图形，例子便一目了然。

1. 开区间 $(a, b)$ 的任一点 $x$ 都不是孤立点。
2. 闭区间 $[a, b]$ 的任一点 $x$ 都不是孤立点。
3. 自然数集 $\mathbb{N}$ 中的每一点都是孤立点。
4. $\mathbb{R}$ 中没有点是孤立的。
5. $\mathbb{Q}$ 中没有点是孤立的。

在每种情形下，我们都应尝试找出一个区间 $(x-c, x+c)$，它除该点本身外与集合再无其他交点；或者说明这样的区间并不存在。J

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.2.3 Points of Accumulation（聚点）</span>

我们考虑的大多数集合都含有无穷多个点。虽然孤立点偶尔也引人注目，但更有可能的情形是，我们对那些并非孤立的点更感兴趣。这些点具有这样的性质：每个包含它们的区间都含有该集合的许多点。事实上，我们感兴趣的是任何具有如下性质的点 $x$：区间 $(x-c, x+c)$ 与集合 $E$ 相交于无穷多个点。即使 $x$ 本身不属于 $E$，这种情形也可能发生。我们把这样的点称为该集合的 point of accumulation（聚点）。聚点本身不必属于该集合。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**Definition 4.5: (Accumulation Point 聚点)**</span>

设 $E$ 是一个实数集合。任一点 $x$（不必然在 $E$ 中）被称为 $E$ 的一个聚点（accumulation point），如果对每个 $c > 0$，交集

```math
(x-c, x+c) \cap E
```

都含有无穷多个点。

因此，$E$ 的一个聚点是这样一个点：它本身可能属于也可能不属于 $E$，但在 $E$ 中拥有许多邻近的点。

> **[note] 原文注意（Note）:**
> 定义要求对一切 $c > 0$，交集 $(x-c, x+c) \cap E$ 都含有 $E$ 的无穷多个点。在检验一个点是否为聚点时，更为可取的做法也许只是检验该交集中至少存在一个点（除 $x$ 本身外）。如果总是至少有一个这样的点，那么事实上必定存在无穷多个（习题 4.2.18，Exercise 4.2.18）。


---


> <span style="color:#1e8449;">**[note] Note（译者注）——跨课程连接：聚点是序列收敛的"几何对偶"**</span> TBB 的初学者常常困惑：聚点的定义（每个邻域含无穷多个点）和序列极限的定义（$\forall\varepsilon>0, \exists N, \forall n\ge N, |s_n-L|<\varepsilon$）看起来完全不同，但它们之间有精密的关联。关键区别在于：序列极限要求"从某项起所有项都进入 $\varepsilon$ 邻域"，而集合聚点只要求"每个邻域内都有无穷多个点"——不关心邻域**外**发生了什么。因此，如果序列取无限多个不同的值且收敛到 $L$，那么 $L$ 必然是值集的聚点（例如 $s_n=1/n$ 的值集以 $0$ 为聚点）。但反过来不成立：$s_n=(-1)^n$ 的值集 $\{-1,1\}$ **没有**聚点（因为邻域 $(0.5,1.5)$ 只含一个点 $1$，不是无穷多），但该序列不收敛。更微妙的是，常数列 $s_n=0$ 收敛到 $0$，但值集 $\{0\}$ 也没有聚点——这说明"序列收敛"和"值集有聚点"**并非等价**（差异来自重复取值）。真正的等价表述需要借助 §5.1.2 的序列式极限定义（Definition 5.4）：$\lim_{x\to x_0}f(x)=L$ 当且仅当对定义域中**任意**收敛到 $x_0$ 的序列，其函数值序列都收敛到 $L$。聚点概念之所以是整座"极限理论大厦"的基石，正是因为它保障了"存在任意逼近的序列"——没有聚点，极限定义就无从谈起（参见 Definition 5.1 中对 $x_0$ 必须是聚点的坚持）。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">Example 4.6</span>

再一次，只要画出图形，例子便一目了然。

---

<!-- page 166: 书页 150, §4.2 Points（点） -->
> <span style="color:#7f8c8d;"> p 150 ｜ §4.2 Points（点）</span>

> <span style="color:#7f8c8d;">TBB §4.2.3, p.150</span>

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">Example 4.6（例 1–5）</span>

1. 开区间 $(a, b)$ 的每一点都是 $(a, b)$ 的一个聚点。此外，两个端点 $a$ 与 $b$ 也是 $(a, b)$ 的聚点（尽管它们本身并不属于 $(a, b)$）。
2. 闭区间 $[a, b]$ 的每一点都是 $(a, b)$ 的一个聚点。区间之外的任何点都不能成为 $(a, b)$ 的聚点。
3. 自然数集 $\mathbb{N}$ 完全没有聚点。
4. $\mathbb{R}$ 的每一点都是聚点。
5. 实数轴上的每一点，无论有理还是无理，都是集合 $\mathbb{Q}$ 的聚点。


---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.2.4 Boundary Points（边界点）</span>


---


> <span style="color:#1e8449;">**[note] Note（译者注）——构建主义脚手架：用一个统一判据把握四种点**</span> §4.2 介绍了四种点——内点、孤立点、聚点、边界点——容易混淆。这里提供一个以"邻域交集"为统一语言的分类框架。设集合 $E \subseteq \mathbb{R}$，点 $x \in \mathbb{R}$。对于足够小的 $c>0$，观察邻域 $(x-c, x+c)$ 与 $E$ 的交集和与 $E^c$（补集）的交集：
>
> | 类型 | $(x-c,x+c)\cap E$ | $(x-c,x+c)\cap E^c$ | $x\in E$? |
> |------|-------------------|---------------------|-----------|
> | **内点** | 整个邻域（$\supseteq$ 某邻域） | 空（对某邻域） | 是 |
> | **孤立点** | 仅 $\{x\}$ | 除 $x$ 外的全部 | 是 |
> | **聚点** | 无穷多点 | 任意 | 不一定 |
> | **边界点** | 非空 | 非空 | 不一定 |
>
> 这张表揭示了一个深层结构：四种定义本质上是对"点附近，集合内与集合外的势力分布"的不同回答。内点 = 全是"我方领土"；孤立点 = 只有自己一个哨兵；聚点 = 有无限多友军逼近（不管自己在不在集合内）；边界点 = 两侧都有势力。这个分类穷尽了所有可能的"局部势力分布"吗？实际上**没有**——还存在"外点"（exterior point）：补集的内点，即存在一个邻域完全包含在补集中。外点 + 内点 + 边界点构成对全空间 $\mathbb{R}$ 的一个划分（互斥且覆盖），这是后续 §4.3 开集/闭集理论的基础。🎥 *Colding 教授在 MIT 18.100B 中讲到开集时也强调了这种"局部视角"*："So the idea is that for each element, there exists some ball centered at that point... contained in O."（翻译：核心思想是，对于集合中的每个元素，都存在一个以该点为中心的球完全包含在 O 中。）这种"逐点检查"的局部化思维方式，也是你学过的算法设计中分治策略（CLRS §4）在数学定义层面的一个体现。

区间 $(a, b)$ 与 $[a, b]$ 具有一种看似"边缘"（edge）的东西。点 $a$ 与 $b$ 标志出集合内部（即内点 interior point）与集合"外部"之间的分界。这种带有一个介于内外之间的边界概念的"内/外"说法极为有用，但需要一个精确的定义。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**Definition 4.7: (Boundary Point 边界点)**</span>

设 $E$ 是一个实数集合。任一点 $x$（不必然在 $E$ 中）被称为 $E$ 的一个边界点（boundary point），如果每个区间 $(x-c, x+c)$ 都至少含有 $E$ 的一个点，并且也至少含有一个不属于 $E$ 的点。

这个定义应用于区间 $(a, b)$ 与 $[a, b]$ 时很容易，但对一般集合则较难想象。对这些区间而言，能立即看出满足该定义的只有两个端点，而这两个端点正是我们自然而然会称之为位于边界上的点。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">Example 4.8</span>

这些例子并非全都一目了然，而需要对定义进行仔细的思考。

1. 开区间 $(a, b)$ 仅有的边界点就是两个端点 $a$ 与 $b$。
2. 闭区间 $[a, b]$ 仅有的边界点就是两个端点 $a$ 与 $b$。
3. 自然数集 $\mathbb{N}$ 中的每一点都是边界点。
4. 集合 $\mathbb{R}$ 完全没有边界点。
5. 实数轴上的每一点，无论有理还是无理，都是集合 $\mathbb{Q}$ 的边界点。（请对此思考片刻！）


---


> <span style="color:#1e8449;">**[note] Note（译者注）——第一性原理：为什么$\mathbb{Q}$的每一点都是边界点？**</span> Example 4.8 中第 5 条——"实数轴上的每一点都是 $\mathbb{Q}$ 的边界点"——可能是整个 §4.2 中最反直觉的断言。你可能会想：$0.5$ 明明在 $\mathbb{Q}$ 里面，为什么它不是内点而是边界点？答案恰好揭示了"内"与"边界"的根本区别：内点要求存在一个**完全**由集合内的点构成的邻域；但 $\mathbb{Q}$ 在 $\mathbb{R}$ 中"处处是洞"——任何开区间 $(x-c, x+c)$ 内都既有有理数也有无理数（这是 $\mathbb{R}$ 的基本性质，来自 §1 的完备性公理的推论）。因此，从"内部视角"看，$\mathbb{Q}$ 的每个点都紧贴着集合外（无理数），每个点都是边境哨所。同理，每个无理数也是 $\mathbb{Q}$ 的边界点，因为它虽然不在集合内，但任何邻域都包含有理数。$\mathbb{Q}$ 是一个"全是边界、没有内部"的集合——这种集合后来被称为**边界集**（boundary set）或**无处稠密集**的极端情况。这个例子为你提供了一个思维工具：当你需要判断某个实数集合的拓扑性质时，先问"$\mathbb{Q}$ 在这一点处是什么类型？"——用 $\mathbb{Q}$ 作为基准参照系。这与算法设计中"从已知特例出发推广到一般情形"的策略一致——例如先理解数组上的二分搜索，再推广到二叉搜索树（BST）。


---

### <span style="color:#2471a3;">**[exercises]**</span><span style="color:#c0392b">4.2 Points（点）习题区</span>

<!-- page 167: 书页 151, §4.2 Points（点）, Problems -->
> <span style="color:#7f8c8d;"> p 151 ｜ §4.2 Points（点）, Problems</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.151），按约定保留英文原文，不收录。</span>

---


<!-- page 168: 书页 152, §4.2 Points（点）, Problems -->
> <span style="color:#7f8c8d;"> p 152 ｜ §4.2 Points（点）, Problems</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.152），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.3 Sets（集合）</span>

<!-- page 169: 书页 153, §4.3 Sets（集合） -->
> <span style="color:#7f8c8d;"> p 153 ｜ §4.3 Sets（集合）</span>

> <span style="color:#7f8c8d;">TBB §4.3, p.153</span>

---

我们现在开始对实数集合（set of real numbers）进行分类。分析学中几乎所有的概念（极限、导数、积分等），只要有了一个对集合进行分类的框架，就能被更好地理解。到目前为止，最重要的概念当属闭集（closed set）与开集（open set）。这是许多高等数学的基础，并引出了被称为拓扑学（topology）的学科，而拓扑学对于理解数学的许多领域都是根本性的。在实直线上，我们能够掌握开集与闭集，并且精确地描述它们究竟是什么。

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.3.1 Closed Sets（闭集）</span>

在数学的许多领域中，词语 "closed"（闭）被用来表示某种运算保持在某个系统之内。例如，自然数集 $\mathbb{N}$ 对加法和乘法是封闭的（其中任意两个数的和或乘积仍是自然数），但对减法和除法并不封闭（2 和 3 是自然数，但 $2-3$ 和 $3/2$ 却不是）。这个词最初正是用来表示那些在"取聚点"这一运算下保持封闭的实数集合。如果所有的聚点（point of accumulation）都属于这个集合，那么该集合就称为是闭的。这个术语一直沿用至今，并且也许是 "closed" 一词最广为人知的用法。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**定义 4.9（Closed 闭集）**</span> 设 $E$ 是实数集合。如果 $E$ 的每一个聚点都属于集合 $E$，则称集合 $E$ 是闭的（closed）。


---

> <span style="color:#1e8449;">**[note] Note（译者注）——"闭"的第一性原理：对聚点运算封闭**</span> TBB 在此给出了一个极其优雅的动机："closed"一词最初正是用来表示那些在"取聚点"这一运算下保持封闭的实数集合——如果所有的聚点都属于这个集合，那么该集合就称为是闭的。这与你在离散数学（6.042J）中学过的"封闭性"概念一脉相承：自然数对加法封闭（任意两个自然数之和仍是自然数）；闭集对"取聚点"封闭（集合的任意聚点仍属于该集合）。从第一性原理追问：为什么空集 ∅ 是闭的？因为它根本没有聚点——"对所有聚点，该聚点属于集合"这个全称陈述在前提为假时自动为真（空虚真理，vacuous truth，6.042J 命题逻辑中的 → 的真值表正好解释了这一点）。同样地，自然数集 N 也是闭的——它没有聚点，所以满足闭集定义。这一观察也暗示了：闭集不一定"密集"，N 作为闭集，其每个点反而是孤立的（见定义 4.3）。这里的核心洞见是：**数学概念的定义选择不是随意的——它被设计来让某种"封闭性"恰好成立，然后所有定理都从这个设计自然流出。**

---

因此，一个集合 $E$ 若不是闭的，则意味着存在 $E$ 的某个聚点不属于 $E$。特别地，一个没有聚点的集合必然是闭的，因为此时没有任何点需要检验。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">**例 4.10**</span> 这些例子是直接的，因为我们此前已经描述过这些集合的全部聚点。

1. 空集 $\emptyset$ 是闭的，因为它包含它的所有聚点（它根本没有聚点）。

2. 开区间 $(a, b)$ 不是闭的，因为两个端点 $a$ 和 $b$ 是 $(a, b)$ 的聚点，但它们却不属于该集合。

3. 闭区间 $[a, b]$ 是闭的，因为只有已经属于该集合的点才是它的聚点。

4. 自然数集 $\mathbb{N}$ 是闭的，因为它没有任何聚点。

5. 实直线 $\mathbb{R}$ 是闭的，因为它包含它的所有聚点，即每一个点。

6. 有理数集 $\mathbb{Q}$ 不是闭的。实直线上的每一个点，无论是有理点还是无理点，都是 $\mathbb{Q}$ 的聚点，但该集合却不包含任何无理数。

---


<!-- page 170: 书页 154, §4.3 Sets（集合） -->
> <span style="color:#7f8c8d;"> p 154 ｜ §4.3 Sets（集合）</span>

> <span style="color:#7f8c8d;">TBB §4.3, p.154</span>

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">集合的闭包（The Closure of a Set）</span>

如果一个集合不是闭的，那是因为它遗漏了某些"本应"属于它的点——这些点本应在此，因为它们是聚点，却不在集合中。有些场合下，最好把这些点加进来，考虑一个更大的集合，它由原来的集合连同那些可能原本不属于该集合的"碍事"的聚点共同组成。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**定义 4.11（Closure 闭包）**</span> 设 $E$ 是任意实数集合，并设 $E'$ 表示 $E$ 的所有聚点构成的集合。那么集合

```math
\overline{E} = E \cup E'
```

称为集合 $E$ 的闭包（closure）。

---

例如，$\overline{(a, b)} = [a, b]$，$\overline{[a, b]} = [a, b]$，$\overline{\mathbb{N}} = \mathbb{N}$，且 $\overline{\mathbb{Q}} = \mathbb{R}$。这些观察都是轻而易举的，因为我们知道这些集合的聚点是什么。

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.3.2 Open Sets（开集）</span>

最初，"open"（开）一词被用来表示一个不是闭的集合。后来人们意识到，把"开"简单等同于"非闭"是一种浪费——"非闭集"这一类并不具有太多普遍的意义。如今这个词反而被用来表示一种对照性的观念——一种并非严格对立的观念，只是处于另一个极端。这也许有些不尽如人意，因为现在一个不是开的集合并不一定就是闭的。事实上，有些集合既开又闭，而有些集合既不开也不闭。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**定义 4.12（Open 开集）**</span> 设 $E$ 是实数集合。如果 $E$ 的每一个点也都是 $E$ 的内点（interior point），则称 $E$ 是开的（open）。


---

> <span style="color:#1e8449;">**[note] Note（译者注）——开集："每个点都深深位于内部"**</span> TBB 指出，"open"最初被用来表示"不是闭的集合"，但后来数学家意识到这是对术语的浪费——非闭集这一类并不具有太多普遍的意义。如今"开"被重新定义为：集合中每个点都是内点（即对每个点 x，存在以 x 为中心的一个完整小区间完全包含在集合内）。注意这里的量词结构：开集是 ∀x∈E, ∃δ>0: (x−δ, x+δ)⊂E；而闭集是 ∀z（若 z 是 E 的聚点，则 z∈E）。这两种定义的逻辑形式完全不同（6.042J 可验证：开集定义是 ∀∃ 形式，闭集定义是 ∀(P→Q) 形式），这恰恰说明了为什么"非开"不是"闭"、"非闭"也不是"开"——这四种组合在逻辑上都是可能的。事实上，TBB 随后指出 R 和 ∅ 是仅有的两个既开又闭的集合（在 R 中），而 [a,b) 这样的半开区间则既不开也不闭。🎥 Colding 教授在课堂上反复强调开集和闭集是通过补集互相对偶的（"a subset is said to be closed if the complement is open"）（翻译：若补集是开的，则该子集称为闭的），这正是定理 4.16 的核心。

---

因此，$E$ 的每一个点都不仅仅是集合 $E$ 中的一点，而且可以说是深深处于集合的内部。对于 $E$ 中的每一点 $x_0$，都存在某个正数 $\delta$，使得所有位于 $E$ 之外的点到 $x_0$ 的距离都至少为 $\delta$。注意（Note）这意味着一个开集不可能包含它的任何边界点（boundary point）。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">**例 4.13**</span> 这些例子是直接的，因为我们之前在 4.2.1 节讨论内点的语境中已经见过它们。

1. 空集 $\emptyset$ 是开的，因为它不含任何不是集合内点的点。（这是第一个既开又闭的集合的例子。）

2. 开区间 $(a, b)$ 是开的，因为开区间 $(a, b)$ 的每一个点 $x$ 都是内点。

3. 闭区间 $[a, b]$ 不是开的，因为该集合中存在一些点（即两个端点 $a$ 和 $b$）属于该集合却不是内点。

4. 自然数集 $\mathbb{N}$ 没有内点，因此这个集合不是开的；它的所有点都不是内点。

---

<!-- page 171: 书页 155, §4.3 Sets（集合） -->
> <span style="color:#7f8c8d;"> p 155 ｜ §4.3 Sets（集合）</span>

> <span style="color:#7f8c8d;">TBB §4.3, p.155</span>


---

<span style="color:#2471a3;">**[example]**</span> **Example 4.13（续）：**

5. 实数集 $\mathbb{R}$ 中的每一个点都是内点（interior point），因此 $\mathbb{R}$ 是开集（open set）。（记住，$\mathbb{R}$ 同时也是闭集（closed set），所以它既开又闭。注意，$\mathbb{R}$ 与 $\emptyset$ 是仅有的两个既开又闭的集合的例子。）

6. 有理数集 $\mathbb{Q}$ 中没有哪个点是内点，因此 $\mathbb{Q}$ 肯定不是开集。

---

<span style="color:#2471a3;">**[text]**</span> 集合的内部（The Interior of a Set）

若一个集合不是开集，那是因为它含有一些"本不该"在那里的点，因为这些点不是内点。有些场合下，最好的做法是把这些点扔掉，转而考虑一个完全由内点组成的更小的集合。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#c0392b">Definition 4.14（Interior 内部）</span> <span style="color:#00838f">设 $E$ 是任意实数集合。则集合 $\operatorname{int}(E)$ 表示 $E$ 的所有内点组成的集合，称为集合 $E$ 的内部（interior）。</span>

例如，$\operatorname{int}((a,b)) = (a,b)$，$\operatorname{int}([a,b]) = (a,b)$，$\operatorname{int}(\emptyset) = \emptyset$，且 $\operatorname{int}(\mathbb{Q}) = \emptyset$。这些都是显而易见的观察结果，因为我们知道这些集合的内点是什么。

---

<span style="color:#2471a3;">**[text]**</span> 开集的分支区间（Component Intervals of Open Sets）

想想你所能想到的最一般的开集 $G$。最初级的、略显天真的猜想可能是任意开区间 $G = (a,b)$。我们可以做得稍好一些。两个这样的开区间的并集怎么样：

```math
G = (a, b) \cup (c, d)?
```

若这两个区间不相交，那么我们自然倾向于认为 $G$ 有"两个分支（components）"。容易看出其中的每个点都是内点。我们不必止步于两个分支区间；任意多个都可以：

```math
G = (a_1, b_1) \cup (a_2, b_2) \cup (a_3, b_3) \cup \cdots \cup (a_n, b_n).
```

论证完全相同，而且十分初等。若 $x$ 是该集合中的一点，则 $x$ 是内点。事实上，我们可以取一列这样的开区间的并，显然会得到一个开集。举一个具体的例子：

```math
(-\infty, -3) \cup (1/2, 1) \cup (1/8, 1/4) \cup (1/32, 1/16) \cup (1/128, 1/64) \cup \ldots .
```

到了这一步，我们的想象力就停滞了，很难再想出别的例子——除非正是以这种方式把开区间一个接一个地串接起来。这提示我们：也许所有开集都具有这种结构。它们要么是开区间，要么是一列开区间的并。下面的定理刻画了所有实数开集，并揭示了它们的精确结构。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**Theorem 4.15**</span> 设 $G$ 是非空实数开集。则存在唯一一列（有限或无限）两两不相交的开区间

```math
(a_1, b_1), (a_2, b_2), (a_3, b_3), \ldots, (a_n, b_n), \ldots
```

称为 $G$ 的分支区间（component intervals），使得

```math
G = (a_1, b_1) \cup (a_2, b_2) \cup (a_3, b_3) \cup \cdots \cup (a_n, b_n) \cup \ldots .
```

---

<!-- page 172: 书页 156, §4.3 Sets（集合） -->
> <span style="color:#7f8c8d;"> p 156 ｜ §4.3 Sets（集合）</span>

> <span style="color:#7f8c8d;">TBB §4.3, p.156</span>


---

<span style="color:#2471a3;">**[proof]**</span> **Proof（Theorem 4.15 的证明）：**

> 证明：任取一点 $x \in G$。我们知道必然存在某个区间 $(a, b)$，它包含点 $x$ 且含于集合 $G$。这是因为 $G$ 是开集，故 $G$ 中每一点都是内点。我们需要取这样的区间中最大的一个。描述它的最直接方式，是写出
>
> ```math
> \alpha = \inf\{t : (t, x) \subset G\}
> ```
>
> 与
>
> ```math
> \beta = \sup\{t : (x,t) \subset G\}.
> ```
>
> 注意 $\alpha < x < \beta$。于是 $I_x = (\alpha, \beta)$ 称为 $G$ 中含有 $x$ 的分支（component）。（这里 $\alpha$ 可能等于 $-\infty$，$\beta$ 也可能等于 $\infty$。）
>
> 关于分支，我们需要的一个性质如下：若 $x$ 与 $y$ 属于同一个分支，则 $I_x = I_y$。若 $x$ 与 $y$ 不属于同一个分支，则 $I_x$ 与 $I_y$ 没有公共点。这是容易验证的（Exercise 4.3.21）。
>
> 接下来剩下的任务，就是按定理的要求把各分支列出来。若集合族 $\{I_x : x \in G\}$ 是有限的，那么这毫无困难。若它是无限的，我们就需要一点巧妙的策略。
>
> 设 $r_1, r_2, r_3, \ldots$ 是集合 $G$ 中全部有理数的一个列举。我们构造 $G$ 的分支列表，第一步写下 $(a_1, b_1) = I_{r_1}$。第二个分支必须与第一个分支不相交。我们不能简单地选取 $I_{r_2}$，因为若 $r_2$ 属于 $(a_1, b_1)$，那么实际上 $(a_1, b_1) = I_{r_1} = I_{r_2}$。
>
> 取而代之，我们沿着数列 $r_1, r_2, r_3, \ldots$ 行进，直到碰到第一个不属于区间 $(a_1, b_1)$ 的项，记作 $r_{m_2}$。于是它用来定义我们的下一个区间：$(a_2, b_2) = I_{r_{m_2}}$。若不存在这样的点，则过程终止。这一过程归纳地继续下去，得到一列开区间：
>
> ```math
> (a_1, b_1), (a_2, b_2), (a_3, b_3), \ldots, (a_n, b_n), \ldots,
> ```
>
> 它可能是无限的，也可能是有限的。在第 $k$ 步，选取一点 $r_{m_k}$，使得 $r_{m_k}$ 不属于迄今已选出的任何分支。若这一步无法完成，则过程终止，只产生有限个分支的列表。
>
> 最后，验证以下三点即可完成证明：(i) $G$ 中每一点都落在这些区间之一中；(ii) 这些区间中任一点都属于 $G$；(iii) 序列中的各个区间必两两不相交。$\square$

---


<!-- page 173: 书页 157, §4.3 Sets（集合） -->
> <span style="color:#7f8c8d;"> p 157 ｜ §4.3 Sets（集合）</span>

> <span style="color:#7f8c8d;">TBB §4.3, p.157</span>

<span style="color:#2471a3;">**[proof]**</span> Theorem 4.15 证明（收尾，续上页）：


---

> <span style="color:#1e8449;">**[note] Note（译者注）——证明策略模板：「有理数枚举消歧法」**</span> 定理 4.15 断言 R 中任意非空开集都可以唯一地表示为至多可数个两两不交的开区间的并。这个定理的证明使用了一套精巧的策略，值得作为模板收藏：**(1)** 对每个点 x∈G，利用 inf/sup 构造包含 x 的最大开区间 I_x = (α,β)（称为 x 所在的分支 component）；**(2)** 证明若两个分支相交则必相等——这建立了等价关系（6.042J 等价关系！两个点属于同一分支 iff I_x = I_y）；**(3)** 关键技巧：利用 G∩Q 的可数性来"列举"分支——因为每个分支至少含一个有理数，沿 Q 的枚举序列依次选取未出现过的分支。这一技巧精确地避免了重复选取同一分支的问题（如果简单地对每个 x 取 I_x，则会因"同一分支的多个代表点"而导致重复）。该证明同时展示了 R 的第二可数性（second countability）的实质——Q 在 R 中稠密，而 Q 是可数的。这也解释了为什么在一般拓扑空间中这个结论不一定成立。

> 对于 (i)，注意到若 $x \in G$，则分支（component）$I_x$ 中必定含有有理数。
> 事实上，在有理数的编号列表中，存在一个最早出现的数 $r_k$ 属于该分支。
> 但于是 $x \in I_{r_k}$，从而我们必定在某一阶段选取了区间 $I_{r_k}$。
> 因此 $x$ 确实属于这些区间之一。
>
> 对于 (ii)，注意到若 $x \in G$，则 $I_x \subset G$。
> 因而这些区间中的每一个点都属于 $G$。
>
> 对于 (iii)，考虑我们构造出的数列中的某一对区间。
> 后选取的那个区间被要求含有一个点 $r_{m_k}$，它不属于先前任何一次选取的区间。
> 而这便意味着新选出的分支与之前所有分支都不相交。
>
> 至此全部细节检验完毕，证明完成。$\square$

---

> <span style="color:#7f8c8d;">本页余下部分为习题区（Exercises 区，书页 p.157，习题 4.3.1–4.3.6），按约定保留英文原文，不收录。</span>

---


<!-- page 174: 书页 158, §4.3 Sets（集合）, Problems -->
> <span style="color:#7f8c8d;"> p 158 ｜ §4.3 Sets（集合）, Problems</span>

> <span style="color:#7f8c8d;">TBB §4.3, p.158</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.158，习题 4.3.7–4.3.22），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.4 Elementary Topology（初等拓扑）</span>

<!-- page 175: 书页 159, §4.4 Elementary Topology（初等拓扑） -->
> <span style="color:#7f8c8d;"> p 159 ｜ §4.4 Elementary Topology（初等拓扑）</span>

> <span style="color:#7f8c8d;">TBB §4.4, p.159</span>

> <span style="color:#7f8c8d;">本页页首为 4.3 习题区（Exercises 区，书页 p.159，含 4.3.22 尾部与 4.3.23 康托尔构造 Cantor construction），按约定保留英文原文，不收录。</span>

对任意空间中的开集与闭集的研究称为拓扑（topology）。

我们现在的目标是在这些概念之间寻找联系，并考察这些集合的性质。

其中大部分内容都是对任意空间中的拓扑学很有用的入门导引（introduction）；也有一些结论专门针对实数直线（real line），而在实数直线上，这些拓扑概念更容易理清。

---

第一个定理建立了开集与闭集之间的联系。

它们并非截然对立。

更恰当的说法是"互补的"（complementary）。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">Theorem 4.16（Open vs. Closed 开集与闭集）</span>


---

> <span style="color:#1e8449;">**[note] Note（译者注）——开/闭对偶与德摩根律**</span> 定理 4.16（A 为开集 ⇔ B=R\A 为闭集）是整个 §4.4 的基石。理解这条定理的最佳方式是把它看作集合运算层面的"对偶原理"（duality principle）。🎥 Colding 教授在 V13 中一语道破："Why is it exactly the opposite? It's because in order to prove that something is closed, it means that the complement is open."（为什么刚好相反？因为要证明某集合是闭的，就意味着它的补集是开的。）这条对偶原理配合德摩根律（De Morgan's laws，6.042J 已学：补集把交变并、并把交变），直接导出了定理 4.17 与 4.18 的完美对称：开集的任意并仍是开集，但只有有限交才保证开；闭集则反过来——任意交仍是闭集，但只有有限并才保证闭。这一对称性是拓扑学公理体系的源头——在一般拓扑学中，"开集族对任意并和有限交封闭"被直接取作拓扑空间的定义公理。

设 $A$ 为实数集合，$B = \mathbb{R} \setminus A$ 为其补集。

则 $A$ 为开集当且仅当（if and only if）$B$ 为闭集。

> **证明。** 若 $A$ 为开集而 $B$ 不是闭集，则存在一点 $z$，它是 $B$ 的聚点却不在 $B$ 中。
>
> 于是 $z$ 必属于 $A$。
>
> 但若 $z$ 是开集中的点，则它必为内点。
>
> 因此存在一个完全包含于 $A$ 的区间 $(z - \delta, z + \delta)$；这样的区间不含 $B$ 的任何点。
>
> 于是 $z$ 不可能是 $B$ 的聚点。
>
> 这是矛盾，从而我们证明了：若 $A$ 为开集，则 $B$ 必为闭集。
>
> 反之，若 $B$ 为闭集而 $A$ 不是开集，则存在一点 $z \in A$，它不是 $A$ 的内点。
>
> 因此每个区间 $(z - \delta, z + \delta)$ 必含有 $A$ 之外的点，即 $B$ 中的点。
>
> 由定义，这意味着 $z$ 是 $B$ 的聚点。
>
> 但 $B$ 是闭集，故位于 $A$ 中的 $z$ 本应属于 $B$。
>
> 这是矛盾，从而我们证明了：若 $B$ 为闭集，则 $A$ 必为开集。$\square$

---


<!-- page 176: 书页 160, §4.4 Elementary Topology（初等拓扑） -->
> <span style="color:#7f8c8d;"> p 160 ｜ §4.4 Elementary Topology（初等拓扑）</span>

> <span style="color:#7f8c8d;">TBB §4.4, p.160</span>

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">Theorem 4.17（Properties of Open Sets 开集的性质）</span>


---

> <span style="color:#1e8449;">**[note] Note（译者注）——为什么无穷交会破坏"开"？**</span> 定理 4.17 指出：任意有限个开集的交集是开集，但"有限"二字不可丢弃。TBB 教材中给出了反例（虽然在本节正文中未展开），而 🎥 Colding 教授在 V13 中用一个生动的例子说明了这一点：取 O_n = (−1/n, 1/n)（n∈N），每个 O_n 都是开区间，但它们的交集 ∩_{n=1}^∞ O_n = {0}——单点集，而单点集在 R 中不是开集（因为不存在包含 0 的开区间完全落在 {0} 内部）。Colding 的总结非常精炼："each On is open, but the intersection of the On's is not open. And the problem, again, is that there are infinitely many of n's."（每个 On 都是开的，但它们的交集不是开的。问题就在于有无穷多个 n。）从第一性原理理解：开集的定义要求对交集里的每个点 x，找到一个 δ 使得 (x−δ,x+δ) 包含在交集中。对有限交，取所有 δ_i 的最小值（min）即可——因为有限个正数的最小值仍是正数。但对无穷交，无穷多个正数的 infimum 可能为零，从而无法找到统一的 δ>0。这正是分析学中"有限→无限"转换时反复出现的典型陷阱。

实数开集具有如下性质：

1. 集合 $\emptyset$ 与 $\mathbb{R}$ 是开集。

2. 任意有限个开集的交集是开集。

3. 任意一族开集的并集是开集。

4. 开集的补集是闭集。

> **证明。** 第一个断言是显然的，最后一个我们已经证明，第三个也是容易的。
>
> 因此我们只需证明第二个断言。
>
> 设 $E_1$ 与 $E_2$ 是开集。
>
> 为证明 $E_1 \cap E_2$ 也是开集，我们需要证明它的每个点都是内点。
>
> 设 $z \in E_1 \cap E_2$。
>
> 由于 $z$ 同时属于 $E_1$ 与 $E_2$，而二者又都是开集，故存在区间
>
> ```math
> (z - \delta_1, z + \delta_1) \subset E_1
> ```
>
> 以及
>
> ```math
> (z - \delta_2, z + \delta_2) \subset E_2 .
> ```
>
> 令 $\delta = \min\{\delta_1, \delta_2\}$。
>
> 则必有
>
> ```math
> (z - \delta, z + \delta) \subset E_1 \cap E_2 ,
> ```
>
> 这表明 $z$ 是 $E_1 \cap E_2$ 的内点。
>
> 由于 $z$ 是任意点，这便证明了 $E_1 \cap E_2$ 是开集。
>
> 既然已对两个开集证得该定理，那么对三个开集也成立，因为
>
> ```math
> E_1 \cap E_2 \cap E_3 = (E_1 \cap E_2) \cap E_3 .
> ```
>
> 任意有限个开集的交集是开集，现在由归纳法（induction）即可推出。$\square$

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">Theorem 4.18（Properties of Closed Sets 闭集的性质）</span>

实数闭集具有如下性质：

1. 集合 $\emptyset$ 与 $\mathbb{R}$ 是闭集。

2. 任意有限个闭集的并集是闭集。

3. 任意一族闭集的交集是闭集。

4. 闭集的补集是开集。

> **证明。** 除第二个断言外，其余断言都是容易的或已经证明。
>
> 我们来证明第二个断言。
>
> 设 $E_1$ 与 $E_2$ 是闭集。
>
> 为证明 $E_1 \cup E_2$ 也是闭集，我们需要证明每个聚点都属于该集合。
>
> 设 $z$ 是 $E_1 \cup E_2$ 的一个聚点，且它不属于该集合。
>
> 由于 $z$ 不属于闭集 $E_1$ 与 $E_2$ 中的任何一个，这个点 $z$ 不可能……

<!-- page 177: 书页 161, §4.4 Elementary Topology（初等拓扑） -->
> <span style="color:#7f8c8d;"> p 161 ｜ §4.4 Elementary Topology（初等拓扑）</span>

> <span style="color:#7f8c8d;">本页页末截断（原文句末为 "cannot be an accumulation"），Theorem 4.18 的证明在书页 p.161 继续。</span>

---


> <span style="color:#7f8c8d;">TBB §4.4, p.161</span>

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理 4.18（闭集的性质，证明收尾）**</span>

> **证明（续）。** 由于 $z$ 不可能是 $E_1$ 或 $E_2$ 中任一集合的聚点，因此存在某个区间 $(z-\delta, z+\delta)$，其中不含 $E_1$ 或 $E_2$ 的任何点。于是该区间不含 $E_1 \cup E_2$ 的任何点，$z$ 终究不是聚点，这与我们的假设相矛盾。既然 $z$ 是任意的聚点，这就证明了 $E_1 \cup E_2$ 是闭集。
>
> 定理对两个闭集成立之后，三个闭集的情形也随之成立，因为
>
> ```math
> E_1 \cup E_2 \cup E_3 = (E_1 \cup E_2) \cup E_3 .
> ```
>
> 任意有限多个闭集的并仍是闭集，这一结论现在可由归纳法（induction）推出。$\square$

---

> <span style="color:#7f8c8d;">本页下方为习题 4.4.1–4.4.9（Exercises 区，书页 p.161），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.5 Compactness Arguments（紧性论证）</span>

<!-- page 178: 书页 162, §4.4 Elementary Topology（初等拓扑） -->
> <span style="color:#7f8c8d;"> p 162 ｜ §4.4 Elementary Topology（初等拓扑）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.162</span>

> <span style="color:#7f8c8d;">本页顶部为习题 4.4.10、4.4.11（Exercises 区，书页 p.162），按约定保留英文原文，不收录。</span>

---

> 本节的部分内容在精简课程中可以删去。若想以最简方式接触紧性论证，除波尔查诺-魏尔斯特拉斯性质（Bolzano-Weierstrass property）外，你可以跳过其余全部内容。就初等实分析的一切目的而言，这一点已经足够。后文中凡是需要紧性论证的证明，我们都会给出一个使用波尔查诺-魏尔斯特拉斯性质的证明，也许还会再给出另一个可以略去的证明。

---

在分析学中，我们经常遇到这样的问题：要从一组「局部（local）」假设出发，推得一个「全局（global）」结论。让我们只聚焦于这一类型中的一个问题，看看可以使用怎样的论证方式。

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">函数的局部有界性（Local Boundedness of a Function）</span>

假设函数 $f$ 在集合 $E$ 的每一点处都局部有界（locally bounded）。这里的意思是：对 $E$ 中的每一点 $x$，存在一个区间 $(x-\delta, x+\delta)$，使得 $f$ 在 $E$ 中落于该区间内的那些点上有界。我们能否由此断定 $f$ 在整个集合 $E$ 上有界？

这样，我们就在集合 $E$ 的每一点 $x$ 处得到了一组局部条件。必定存在数 $\delta_x$ 与 $M_x$，使得

```math
|f(t)| \le M_x \quad \text{for all } t \in E \cap (x - \delta_x, x + \delta_x) .
```

如果可能的话，我们想要的全局条件是：存在某一个数 $M$，它适用于所有 $t \in E$，即

```math
|f(t)| \le M \quad \text{for all } t \in E .
```

两个例子表明，这取决于集合 $E$ 的性质。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">**例 4.19**</span>：函数 $f(x) = 1/x$ 在集合 $(0,1)$ 中的每一点 $x$ 处都局部有界，但它在集合 $(0,1)$ 上并不是有界的。显然 $f$ 不可能在 $(0,1)$ 上有界，因为陈述

```math
\frac{1}{t} \le M \quad \text{for all } t \in (0,1)
```

对任何 $M$ 都不可能成立。但这个函数在此处的每一点 $x$ 处都局部有界。设 $x \in (0,1)$，取 $\delta_x = x/2$ 且 $M_x = 2/x$，则

```math
f(t) = \frac{1}{t} \le \frac{2}{x} = M_x
```

只要

```math
x/2 = x - \delta_x < t < x + \delta_x .
```

这里出了什么问题？这个集合 $E = (0,1)$ 有什么特性，使得上述结论无法推出？点 $0$ 是 $(0,1)$ 的聚点，却不属于 $(0,1)$，因此在这一点上并没有「$f$ 有界」的假设。如果我们假设 $E$ 是闭集，就能避开这个困难。$\blacksquare$

---


<!-- page 179: 书页 163, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 163 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.163</span>

---

<span style="color:#2471a3;">**[example]**</span> **例 4.20**：函数 $f(x)=x$ 在集合 $[0,\infty)$ 中的每一点 $x$ 处都是局部有界（locally bounded）的，但在集合 $[0,\infty)$ 上并不是有界（bounded）的。$f$ 不可能在 $[0,\infty)$ 上有界，这一点是显然的，因为命题


---

> <span style="color:#1e8449;">**[note] Note（译者注）——"局部→全局"为什么需要两个条件：闭 + 有界**</span> TBB 用一对精妙的例子揭示了"局部有界推全局有界"所需要的精确条件。例 4.19（f(x)=1/x 在 (0,1) 上）展示了集合不闭导致的问题：0 是 (0,1) 的聚点但不属于该集合，在 0 附近"局部有界"的假设无法约束 f——f 在趋近 0 时无界。例 4.20（f(x)=x 在 [0,∞) 上）展示了集合无界导致的问题：虽然集合是闭的，但当 x 向右移动时，每个局部的界 M_x = x+1 也随着 x 不断增大，无法找到一个统一的全局上界 M。**两个条件缺一不可**：闭性保证"边界上的聚点"也被局部假设覆盖；有界性保证局部的界不会"无限膨胀"。这两个条件合在一起正是紧性（compactness）的实质——TBB 将在 §4.5.5（定义 4.34）中正式定义紧集 = 闭 + 有界。这个"局部→全局"的模式是你接下来学习一致连续性、Arzelà-Ascoli 等高级主题的心智模型基础。

```math
f(t)=t \leq M \quad \text{for all } t \in [0,\infty)
```

对任何 $M$ 都不可能成立。但该函数在本集合中每一点 $x$ 处都是局部有界的。设 $x\in[0,\infty)$，取 $\delta_x=1$，$M_x=x+1$，则当 $x-1\lt t\lt x+1$ 时

```math
f(t)=t \leq x+1 = M_x .
```

---

这里的问题出在何处？集合 $E=[0,\infty)$ 究竟具有什么性质，使得上述结论无法成立？这个集合是闭集（closed set），因而包含它的全部聚点（point of accumulation），所以我们在前一例中看到的困难在这里不会出现。真正的困难在于这个集合太大了：当我们向右移动时，它容许越来越大、越来越大的界。如果我们假定 $E$ 是有界的，就可以避开这一困难。$\square$

---

确实，正如我们将要看到的，现在我们已到达解决该问题所需的正确假设。我们一直在寻找的定理版本如下：

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理**</span>：设函数 $f$ 在闭且有界集合 $E$ 的每一点处都局部有界，则 $f$ 在整个集合 $E$ 上有界。

---

利用实数闭有界集合（closed and bounded sets）的这些特殊性质所做的论证，称为紧性论证（compactness arguments）。它们最常被用来证明某个局部性质具有全局性的含义，而这正是我们的有界性定理的本质。现在我们用几种不同的紧性论证来解决我们的问题。在分析学中，这些论证中的每一种都将成为证明定理的强有力工具。今后会出现许多这样的情形：某个局部性质必须被证明在全局上成立，紧性将在其中扮演重要角色。

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.5.1 Bolzano-Weierstrass Property（波尔查诺-魏尔斯特拉斯性质）</span>

闭有界集合具有一个特殊性质，可以用它来设计紧性论证。该性质本质上是对第 2.11 节中见过的关于收敛子列（convergent subsequence）的性质的复述。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理 4.21（波尔查诺-魏尔斯特拉斯性质，Bolzano-Weierstrass Property）**</span> 一个实数集合 $E$ 是闭且有界的，当且仅当从该集合中取出的每一个点列（sequence）都有一个子列（subsequence）收敛到属于 $E$ 的某一点。


---

> <span style="color:#1e8449;">**[note] Note（译者注）——Bolzano-Weierstrass：从数列到集合的"升级"**</span> 你在 TBB §2.11（定理 2.40）已经学过数列版本的 Bolzano-Weierstrass 定理：R 中任意有界数列必有收敛子列。定理 4.21 将这一性质升级到了集合层面：一个集合 E 是闭且有界的，当且仅当从 E 中取出的每一个点列都有一个子列收敛到 E 中的某一点。注意这里微妙但关键的区别——原来的定理只说"收敛"（极限在 R 中即可），而集合版本要求极限必须落在 E 内部——这正是"闭"的作用。从算法视角来看（联系你在 CLRS 中学的二分搜索），这个定理的证明用到的"取子列"操作类似于分治算法中的"不断缩小区间"：如果 E 无界，你可以构造一个发散到 ±∞ 的序列（类似于二分搜索中目标不在搜索空间内），该序列不可能有收敛子列；如果 E 不闭，你可以构造一个收敛到 E 外部聚点的序列——该序列的所有子列也都收敛到同一个外部点。这两个方向的论证构成了一个优美的"当且仅当"特征刻画。

---

<span style="color:#2471a3;">**[proof]**</span> **证明**：

> 假定 $E$ 既是闭的又是有界的，并设 $\{x_n\}$ 是从 $E$ 中取出的一个点列。由于 $E$ 有界，这个点列 $\{x_n\}$ 也必然有界。我们应用数列的波尔查诺-魏尔斯特拉斯定理（定理 2.40）得到一个收敛的子列 $\{x_{n_k}\}$。若 $x_{n_k}\to z$，那么由于子列的所有点都属于 $E$，要么该数列在某一项之后恒为常数，要么 $z$ 是 $E$ 的一个聚点。无论哪种情形，我们都能看到 $z\in E$。这就证明了这个定理的一个方向。

> <span style="color:#7f8c8d;">证明的另一方向见下页（p.164）。</span>

---


<!-- page 180: 书页 164, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 164 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.164</span>

---

> <span style="color:#7f8c8d;">接上页 p.163：定理 4.21 的证明续（另一方向）。</span>


---

> <span style="color:#1e8449;">**[note] Note（译者注）——证明策略模板：「反证 + 子列收敛论证」**</span> 第 163 页上使用 Bolzano-Weierstrass 性质证明"局部有界 ⇒ 全局有界"的论证，是你在实分析中将反复遇到的一个证明模板，值得命名和记忆。模板结构如下：**(1) 反证假设**：假设结论不成立（f 在 E 上无界）；**(2) 构造反例序列**：由无界性，对每个 n∈N 可取 x_n∈E 使得 |f(x_n)| > n——这是选择公理的可数版本在发挥作用（6.042J 的函数构造）；**(3) 应用紧性**：由 Bolzano-Weierstrass 性质，{x_n} 有子列 {x_{n_k}} 收敛到某点 z∈E；**(4) 局部条件与全局矛盾**：局部有界性在 z 处提供了一个控制区间 (z−δ,z+δ) 和界 M_z，但对于充分大的 k，x_{n_k} 落在这个区间内，于是 |f(x_{n_k})| ≤ M_z 与 |f(x_{n_k})| > n_k 矛盾。"构造反例序列→收敛子列→局部条件产生矛盾"这条推理链条，将贯穿整个 Chapter 5-7。

<span style="color:#2471a3;">**[proof]**</span> **证明（续）**：

> 在相反方向上，我们假定一个事先不知道是否闭或有界的集合 $E$ 具有波尔查诺-魏尔斯特拉斯性质。那么 $E$ 不可能是无界的。例如，若 $E$ 无界，则存在 $E$ 中的点列 $\{x_n\}$，使得 $x_n\to\infty$ 或 $x_n\to-\infty$，而该点列的任何子列都不收敛，这与假设矛盾。
>
> 另外，$E$ 必然是闭的。若非如此，则存在一个不属于 $E$ 的聚点 $z$。这意味着存在 $E$ 中的点列 $\{x_n\}$ 收敛到 $z$。但 $\{x_n\}$ 的任何子列也会收敛到 $z$，而由于 $z\notin E$，我们再次得到矛盾。$\square$

---

这个定理也可以解释为关于聚点的一个陈述。

---

<span style="color:#2471a3;">**[corollary]**</span> <span style="color:#c0392b">**推论 4.22**</span>：一个实数集合 $E$ 是闭且有界的，当且仅当 $E$ 的每一个无限子集（infinite subset）都有一个属于 $E$ 的聚点。

---

让我们用波尔查诺-魏尔斯特拉斯性质来证明我们关于局部有界性的定理。

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理**</span>：设函数 $f$ 在闭且有界集合 $E$ 的每一点处都局部有界，则 $f$ 在整个集合 $E$ 上有界。

---

<span style="color:#2471a3;">**[proof]**</span> **证明（波尔查诺-魏尔斯特拉斯紧性论证）**：

> 要使用这一论证，我们需要构造 $E$ 中一个可用的点列。我们的证明是反证法（proof by contradiction）。若 $f$ 在 $E$ 上无界，则必存在从 $E$ 中取出的点列 $\{x_n\}$，使得对所有 $n$ 都有 $|f(x_n)|>n$。
>
> 若这样的点列无法选出，那么在某一阶段——比方说第 $N$ 阶段——不再有满足 $|f(x_N)|>N$ 的点，此时 $N$ 就是一个上界（upper bound）。
>
> 由紧性（即由定理 4.21），存在一个收敛的子列 $\{x_{n_k}\}$ 收敛到一点 $z\in E$。由局部有界的假设，存在一个开区间（open interval）$(z-\delta,\,z+\delta)$ 和一个数 $M_z$，使得每当 $t$ 属于 $E$ 且位于该区间内时都有 $|f(t)|\leq M_z$。
>
> 但对所有足够大的 $k$，点 $x_{n_k}$ 必属于区间 $(z-\delta,\,z+\delta)$。于是两个陈述 $|f(x_{n_k})|>n_k$ 与 $|f(x_{n_k})|\leq M_z$ 不可能对所有大的 $k$ 同时成立，因此我们得到了矛盾，定理得证。$\square$

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.5.2 Cantor's Intersection Property（康托尔交集性质）</span>

> **提高部分（Enrichment section）**：本节为选读内容，可以省略。

一个著名的紧性论证——在分析中经常使用——涉及一列递降集合（descending sequence of sets）的交集；也就是说，一列满足

```math
E_1 \supset E_2 \supset E_3 \supset E_4 \supset \cdots
```

的集合序列。

---


<!-- page 181: 书页 165, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 165 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.165</span>

这个序列满足什么条件才能蕴含 $\bigcap_{n=1}^{\infty} E_n \neq \emptyset$ 呢？

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">Example 4.23</span>

有一个例子表明确实需要某些条件。假设对每个 $n \in \mathbb{N}$ 都令 $E_n = (0, 1/n)$。于是

```math
E_1 \supset E_2 \supset E_3 \supset \ldots,
```

所以 $\{E_n\}$ 是一个交集为空的递减集合序列（descending sequence of sets）。序列 $F_n = [n, \infty)$ 的情形同样如此。注意，序列 $\{E_n\}$ 中的集合是有界的（但不闭），而序列 $\{F_n\}$ 中的集合是闭的（但不有界）。 $\blacksquare$

---

在 1879 年的一篇论文中，Cantor（康托尔）描述了下述定理以及它在分析中所起的作用。他指出，这一思想的各种变体在该世纪的大部分时间里早已被使用，特别是被 Lagrange（拉格朗日）、Legendre（勒让德）、Dirichlet（狄利克雷）、Cauchy（柯西）、Bolzano（波尔查诺）和 Weierstrass（魏尔斯特拉斯）等人使用过。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">Theorem 4.24</span>

设 $\{E_n\}$ 是实数的一列 nonempty closed and bounded subsets（非空闭有界子集），满足 $E_1 \supset E_2 \supset E_3 \supset \ldots$。令 $E = \bigcap_{n=1}^{\infty} E_n$。则 $E$ 非空。

> **证明**：对每个 $i \in \mathbb{N}$ 选取 $x_i \in E_i$。序列 $\{x_i\}$ 是有界的，因为每个点都落在有界集 $E_1$ 之内。因此，由 Theorem 4.21 知 $\{x_i\}$ 有收敛子列（convergent subsequence）$\{x_{i_k}\}$。设 $z$ 为该极限。固定一个整数 $m$。由于这些集合是递减的，对所有充分大的 $k \in \mathbb{N}$ 都有 $x_{i_k} \in E_m$。而 $E_m$ 是闭集，由此推出 $z \in E_m$。这对所有 $m \in \mathbb{N}$ 都成立，故 $z \in E$。 $\square$


---

> <span style="color:#1e8449;">**[note] Note（译者注）——Cantor 交集性质：为什么"闭"和"有界"又出现了？**</span> 例 4.23 展示了 Cantor 交集定理需要的两个条件同样缺一不可：E_n = (0, 1/n) 中的集合有界但不闭（交集为空——因为任意正数最终都会被排除，但 0 始终不属于任何 E_n）；F_n = [n, ∞) 中的集合闭但无界（交集也为空——"把洞越推越远"）。只有同时满足闭和有界（即紧性），递减集合族的交集才保证非空。定理 4.24 的证明极其优雅：从每个 E_n 中选一点 x_n（选择公理！），序列 {x_n} 有界（全部落在 E_1 内）→ 由 Bolzano-Weierstrass 有收敛子列 {x_{n_k}}→z→ 由于 E_m 是闭的且对充分大的 k 有 x_{n_k}∈E_m，故 z∈E_m→ 这对所有 m 成立，z 落在全部交集之中。🎥 Colding 教授在 V14 中把这个论证拆成子步骤来讲（"one thing is that you try to prove it. Another thing is that you try to explain to other the proof... if you can divide it into substeps"）（翻译：一件事是你要自己试着证明它；另一件事是向别人解释这个证明……如果你能把它分解成子步骤的话），这是一种极其重要的数学思维习惯：把复杂证明分解为独立引理，逐块攻破。

---

<span style="color:#2471a3;">**[corollary]**</span> <span style="color:#c0392b">Corollary 4.25（Cantor Intersection Theorem，康托尔交集定理）</span>

设 $\{E_n\}$ 是实数的一列非空闭子集，满足

```math
E_1 \supset E_2 \supset E_3 \supset \ldots.
```

若

```math
\operatorname{diameter} E_n \to 0,
```

则交集

```math
E = \bigcap_{n=1}^{\infty} E_n
```

由单个点组成。


---

> <span style="color:#1e8449;">**[note] Note（译者注）——嵌套区间：二分搜索的连续版本**</span> 推论 4.25（Cantor Intersection Theorem）加上直径趋于零的条件后，结论从"交集非空"加强为"交集恰好是一个单点"。这个结果正是你在 CLRS 中学习的二分搜索（binary search）思想的连续版本：二分搜索在每一步将搜索区间减半（长度缩为原来的 1/2），最终"夹逼"出唯一的目标值。推论 4.25 不要求二分——它只要求直径趋于零——但嵌套区间的构造方式（如第 165-166 页上第二个局部有界性证明中的"反复对半分割"）本质上就是二分策略。更进一步，这个定理与实数的完备性（completeness）密切相关：它等价于"R 中没有'洞'"——如果在 Q 中取递减的有界闭区间列（闭=包含端点），交集可能为空（例如取有理端点逼近 √2 的区间序列），正是因为 Q 中有"洞"。嵌套区间定理本质上是 Dedekind 完备性的另一种表述，它和确界原理（§1.9）、单调收敛定理（§2.9）、Bolzano-Weierstrass 定理（§2.11）都是等价的——这也是你在后续学习中会反复见到的"实数的多个等价刻画"主题的开端。

> **证明**：这里，非空闭有界集 $E$ 的 diameter（直径）恰为 $\max E - \min E$，对这样的集合它是存在且有限的（见 Exercise 4.3.15）。由于我们假设直径收缩到零，故至少对所有充分大的 $n$，$E_n$ 必定有界。
>
> $E \neq \emptyset$ 可由 Theorem 4.24 推出。剩下要证 $E$ 只含一个点。设 $x \in E$，$y \in \mathbb{R}$ 且 $y \neq x$。由于 $\operatorname{diameter} E_n \to 0$，存在 $i \in \mathbb{N}$ 使 $\operatorname{diameter} E_i < |x - y|$。因为 $x \in E_i$，$y$ 不可能属于 $E_i$。于是 $y \notin E$，从而 $E = \{x\}$，如所要求。 $\square$

---


<!-- page 182: 书页 166, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 166 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.166</span>

现在我们利用 Cantor intersection property（康托尔交集性质）来组织论证，证明我们关于局部有界性的定理。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">Theorem</span>

设函数 $f$ 在闭有界集 $E$ 的每一点都是 locally bounded（局部有界的）。则 $f$ 在整个集合 $E$ 上有界。

> **证明**（Cantor intersection compactness argument，康托尔交集紧性论证）。要使用这一论证，我们需要构造一列收缩到一点的闭有界集。我们的证明仍然是反证法（proof by contradiction）。假设 $f$ 在 $E$ 上无界。
>
> 由于 $E$ 有界，我们可以假定 $E$ 包含在某个区间 $[a, b]$ 内。把该区间对半分割，形成两个长度相等的子区间，其长度均为 $(b-a)/2$。这两个区间中至少有一个含有 $E$ 的点，且 $f$ 在该区间上无界。称它为 $[a_1, b_1]$。
>
> 现在对区间 $[a_1, b_1]$ 重复同样的操作。把该区间对半分割，形成两个长度相等的子区间，其长度均为 $(b-a)/4$。这两个区间中至少有一个含有 $E$ 的点，且 $f$ 在该区间上无界。称它为 $[a_2, b_2]$。如此归纳地继续这一过程，得到一列递减的区间 $\{[a_n, b_n]\}$，使得第 $n$ 个区间 $[a_n, b_n]$ 的长度为 $(b-a)/2^n$，含有 $E$ 的点，且 $f$ 在 $E \cap [a_n, b_n]$ 上无界。
>
> 由康托尔交集性质，存在唯一的点 $z \in E$ 包含在所有这些区间之中。但根据我们的局部有界假设，存在一个区间 $(z-c, z+c)$，使得 $f$ 在该区间内的 $E$ 的点上有界。然而，对任意足够大的 $n$，区间 $[a_n, b_n]$ 都将完全位于区间 $(z-c, z+c)$ 之内。这将是不可能的，于是我们得到了矛盾，从而证明了定理。 $\square$

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.5.3 Cousin's Property（库赞性质）</span>

**提高部分（Enrichment section）。可省略（may be omitted）。**

另一个紧性论证可以追溯到 19 世纪晚期的 Pierre Cousin（皮埃尔·库赞）。这一论证利用了实数直线的 order（序），考察小区间如何被拼接起来以构成更大的区间。较大的区间 $[a, b]$ 被细分为

```math
a = x_0 < x_1 < \cdots < x_n = b
```

然后表示为有限个互不重叠（nonoverlapping）的子区间的并，这些子区间构成一个 partition（分划）：

```math
[a, b] = \bigcup_{i=1}^{n} [x_{i-1}, x_i].
```

这再次为我们提供了一种紧性论证，因为它给出了一条从局部到整体（from the local to the global）进行论证的途径。

---

<span style="color:#2471a3;">**[lemma]**</span> <span style="color:#c0392b">Lemma 4.26（Cousin 库赞）</span>


---


> <span style="color:#1e8449;">**[note] Note（译者注）——"二分搜索反证"：一个你早已熟悉的证明模板**</span>
>
> 库赞引理的证明使用了一个你其实已经非常熟悉的策略：取区间中点，检验哪个半区间"有问题"，然后递归地深入那个半区间——这本质上就是**二分搜索**（binary search）。在 6.042J 离散数学和 CLRS 算法导论中，你见过二分搜索作为 $O(\log n)$ 查找算法；在这里，它被倒过来用：不断二分，得到一个收缩的区间套 $I_1 \supset I_2 \supset \cdots$，然后调用康托尔交集定理（定理 4.25）引爆矛盾。这种"二分 + 反证"的模式在实分析中反复出现——比如证明Bolzano-Weierstrass定理时也可以这样构造收敛子列（参见 TBB §2.11）。🎥 Colding 教授在 V13 中讲解覆盖与紧致性时也强调了这种"将复杂覆盖归约为有限分割"的思想："如果你能只带走一部分，并且它们仍然会涵盖它"（"if you could just take away some of them and they would still cover it"）——库赞引理正是这种"有限归约"策略在闭区间上的精确形式。
>
> 值得注意的历史细节：Pierre Cousin（皮埃尔·库赞，1867–1933）并非职业数学家，而是一位法国中学数学教师，他的这项工作发表于 1895 年，几乎与 Borel 的开覆盖定理同时代。一个中学教师的工作最终成为现代分析中"紧性论证"家族的一员，这本身就是数学史中令人深思的插曲。

设 $\mathcal{C}$ 是 $[a, b]$ 的闭子区间的一个 collection（集族），具有如下性质：对每个 $x \in [a, b]$，存在 $\delta = \delta(x) > 0$，使得 $\mathcal{C}$ 包含所有满足 $[c, d] \subset [a, b]$、含有 $x$ 且长度小于 $\delta$ 的区间。则存在 $[a, b]$ 的一个分划

```math
a = x_0 < x_1 < \cdots < x_n = b
```

使得对 $i = 1, \ldots, n$ 都有 $[x_{i-1}, x_i] \in \mathcal{C}$。

---


<!-- page 183: 书页 167, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 167 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.167</span>

这个引理（lemma）精确化了下述论断：若一族闭区间（closed intervals）包含了 $[a,b]$ 的所有「充分小」者，则它含有 $[a,b]$ 的一个分割（partition）。我们将经常看到这种分割的用处。它是最基本的一类称为覆盖定理（covering theorems）的工具。粗略地说，一个集合的覆盖（cover）就是一族覆盖该集合的区间，其含义是集合中的每一点都被包含在其中一个或多个区间内。

---

我们用这种语言把库赞引理（Cousin's lemma）中的假设形式化：

<span style="color:#2471a3;">**[definition]**</span> 定义 4.27（库赞覆盖）：<span style="color:#00838f">满足库赞引理假设的闭区间族 $\mathcal{C}$ 称为 $[a,b]$ 的一个库赞覆盖（Cousin cover）。</span>

---

<span style="color:#2471a3;">**[proof]**</span> 证明（库赞引理的证明）：

> 为了得到矛盾，设 $\mathcal{C}$ 不包含区间 $[a,b]$ 的分割。设 $c$ 为该区间的中点，并考虑两个子区间 $[a,c]$ 与 $[c,b]$。若 $\mathcal{C}$ 同时包含区间 $[a,c]$ 和 $[c,b]$ 的分割，那么把这两个分割拼合起来便可得到 $[a,b]$ 的一个分割，而这正是我们假设不可能出现的情形。
>
> 设 $I_1=[a,b]$，并选取 $I_2$ 为 $[a,c]$ 或 $[c,b]$ 中使得 $\mathcal{C}$ 不含其分割的那一个。按此方式归纳地继续下去，得到一列收缩的区间 $I_1\supset I_2\supset I_3\supset\cdots$，使得 $I_n$ 的长度为 $(b-a)/2^{n-1}$，且 $\mathcal{C}$ 不含 $I_n$ 的分割。
>
> 由康托尔交集定理（Cantor intersection theorem，定理 4.25），所有这些区间中存在唯一一点 $z$。
>
> 对充分大的 $n$，区间 $I_n$ 包含 $z$ 且长度小于 $\delta(z)$。于是根据定义，$I_n\in\mathcal{C}$。特别地，$\mathcal{C}$ 确实含有该区间 $I_n$ 的一个分割，因为单独一个区间 $\{I_n\}$ 本身就构成一个分割。但这与序列的选取方式相矛盾，这个矛盾完成了证明。$\square$

---

现在我们改用库赞性质（Cousin's property）来组织论证，重新证明关于局部有界性（local boundedness）的定理。

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">定理</span>：设函数 $f$ 在闭且有界集合 $E$ 的每一点都局部有界，则 $f$ 在整个集合 $E$ 上有界。

<span style="color:#2471a3;">**[proof]**</span> 证明（库赞紧性论证）：

> 集合 $E$ 有界，故包含于某个区间 $[a,b]$ 中。若区间 $[c,d]\subset[a,b]$ 满足下列论断，则称其为「黑色」（black）区间：
>
> 存在一个数 $M$（可以依赖于 $[c,d]$），使得对所有落在区间 $[c,d]$ 内的 $t\in E$，都有 $|f(t)|\le M$。
>
> 所有黑色区间的全体构成 $[a,b]$ 的一个库赞覆盖。这是因为对 $f$ 的局部有界性假设。于是由库赞引理，存在一个由黑色区间组成的 $[a,b]$ 的分割。函数 $f$ 在这有限多个黑色区间中的每一个上（在 $E$ 上）都有界，因此，由于这样的黑色区间只有有限多个，$f$ 必在 $[a,b]$ 中的 $E$ 上有界。而 $[a,b]$ 包含了整个 $E$，于是证明完成。$\square$

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.5.4 Heine-Borel Property（海涅-博雷尔性质）</span>

<!-- page 184: 书页 168, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 168 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5.4, p.168</span>

> <span style="color:#7f8c8d;">**Advanced section**（高级部分）：本节属于高级内容，可略过。</span>

另一个著名的紧性（compactness）性质同样涉及覆盖，正如库赞引理那样，不过这次覆盖由开区间（open intervals）组成。该定理应用广泛，同样包括把局部性质推广为全局性质。你可能会觉得这种紧性论证比其他几种更难掌握。在实数直线上，这里的所有论证都是等价的，而且在多数情况下，任何一个都足以解决问题。那为何不用更简单的那些呢？答案是：在比实数直线更一般的空间中，这些其他版本可能更有用。现在花时间学习它们，会在以后的课程中得到回报。

---

我们研究的这个性质以两位数学家命名：埃米尔·博雷尔（Émile Borel，1871–1956）和海因里希·爱德华·海涅（Heinrich Eduard Heine，1821–1881），他们的名字已与这些思想紧密联系在一起。

---

我们先给出一些定义。

<span style="color:#2471a3;">**[definition]**</span> 定义 4.28（开覆盖）：<span style="color:#00838f">设 $A\subset\mathbb{R}$，并设 $\mathcal{U}$ 是一族开区间。若对每个 $x\in A$，都存在至少一个区间 $U\in\mathcal{U}$ 使得 $x\in U$，则称 $\mathcal{U}$ 为 $A$ 的一个开覆盖（open cover）。</span>

---

<span style="color:#2471a3;">**[definition]**</span> 定义 4.29（海涅-博雷尔性质）：<span style="color:#00838f">若 $A\subset\mathbb{R}$ 的每个开覆盖都可约简为一个有限子覆盖（finite subcover），则称集合 $A$ 具有海涅-博雷尔性质（Heine-Borel property）。</span> 也就是说，若 $\mathcal{U}$ 是 $A$ 的一个开覆盖，则存在 $\mathcal{U}$ 的有限子族 $\{U_1,U_2,\ldots,U_n\}$，使得

```math
A\subset U_1\cup U_2\cup\cdots\cup U_n.
```

---

<span style="color:#2471a3;">**[example]**</span> 例 4.30：任何有限集都具有海涅-博雷尔性质。只需对有限集中的每个元素，从覆盖中各取一个包含它的区间即可。$\square$

---

<span style="color:#2471a3;">**[example]**</span> 例 4.31：集合 $\mathbb{N}$ 不具有海涅-博雷尔性质。例如，考虑开区间族

```math
\{(0,n): n=1,2,3,\ldots\}.
```

虽然这构成 $\mathbb{N}$ 的一个开覆盖，但没有任何有限子族能同样是开覆盖。$\square$

---

<span style="color:#2471a3;">**[example]**</span> 例 4.32：集合 $A=\{1/n : n\in\mathbb{N}\}$ 不具有海涅-博雷尔性质。例如，考虑开区间族

```math
\{(1/n,2): n=1,2,3,\ldots\}.
```

虽然这构成 $A$ 的一个开覆盖，但没有任何有限子族能同样是开覆盖。$\square$

---

在这些例子中观察：$\mathbb{N}$ 是闭集（但无界），而 $A$ 有界（但不是闭集）。我们将在定理 4.33 中证明：集合 $A$ 具有海涅-博雷尔性质，当且仅当该集合既是闭集又是有界的。

---


<!-- page 185: 书页 169, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 169 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5.4, p.169</span>

---

<span style="color:#2471a3;">**[figure]**</span> **图 4.2** 定理 4.33 的证明中出现的两类区间。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理 4.33（Heine-Borel 海涅-博雷尔）**</span> 一个集合 $A \subset \mathbb{R}$ 具有海涅-博雷尔性质（Heine-Borel property），当且仅当 $A$ 既是闭的（closed）又是有界的（bounded）。


---


> <span style="color:#1e8449;">**[note] Note（译者注）——历史的层积：Heine → Borel → 现代紧性**</span>
>
> 海涅-博雷尔定理是分析学中历史层积最厚的定理之一。Heinrich Eduard Heine（海因里希·爱德华·海涅，1821–1881）最初在 1872 年研究函数的一致连续性时，证明了闭区间上的连续函数必一致连续——其中用到了"从任意开覆盖中可取出有限子覆盖"的思想雏形。Émile Borel（埃米尔·博雷尔，1871–1956）在 1895 年的博士论文中将这一思想提炼为独立的定理：闭区间上任意可数个开区间的覆盖都存在有限子覆盖。（Borel 当时只处理了可数覆盖，推广到任意覆盖则是后来的事。）TBB 在 §4.1 提到，"海涅在本章的一些思想中同样扮演着关键角色"——年轻的海涅把唯一性集问题交给了更年轻的 Cantor，而 Cantor 由此开创集合论，这三位数学家（Heine、Cantor、Borel）之间的思想传承，正是 19 世纪末分析学严格化运动的一个缩影。
>
> 从第一性原理来看，Heine-Borel 定理的核心直觉是：**有界性阻止了"无穷逃逸"，闭性阻止了"边界渗漏"**。$\mathbb{N}$ 是闭的但有界性缺失——开覆盖 $\{(-n,n)\}$ 每一项只覆盖有限范围，有限个无法覆盖全体自然数；$A=\{1/n:n\in\mathbb{N}\}$ 有界但闭性缺失——聚点 $0$ 不在集合中，开覆盖可以"从 0 的两侧无限逼近"而永远抓不住 $0$。两个条件缺一不可，正是这个定理的第一性原理。

---

> **证明。** 设 $A \subset \mathbb{R}$ 既是闭的又是有界的，且 $U$ 是 $A$ 的一个开覆盖（open cover）。我们可以假设 $A \neq \emptyset$，否则就无需证明了。设 $[a, b]$ 为包含 $A$ 的最小闭区间（closed interval），即
>
> ```math
> a = \inf\{x : x \in A\} \quad \text{and} \quad b = \sup\{x : x \in A\}.
> ```
>
> 注意到 $a \in A$ 且 $b \in A$。我们将在区间 $[a, b]$ 上应用库赞引理（Cousin's lemma），因此需要先定义 $[a, b]$ 的一个合适的库赞覆盖（Cousin cover）。
>
> 对每个 $x \in A$，由于 $U$ 是 $A$ 的开覆盖，存在一个开区间 $U_x \in U$ 使得 $x \in U_x$。因为 $U_x$ 是开的，所以存在 $\delta(x) > 0$，使得对所有 $t \in (0, \delta(x))$ 都有 $(x - t, x + t) \subset U_x$。这样就在 $A$ 中的点上定义了 $\delta(x)$。
>
> 现在考虑 $V = [a, b] \setminus A$ 中的点。我们还必须为 $V$ 中的点定义 $\delta(x)$。由于 $A$ 是闭的且 $\{a, b\} \subset A$，$V$ 是开的（为什么？）；因此对每个 $x \in V$，存在 $\delta(x) > 0$，使得对所有 $t \in (0, \delta(x))$ 都有 $(x - t, x + t) \subset V$。
>
> 因此我们可以如下得到 $[a, b]$ 的一个库赞覆盖 $\mathcal{C}$：若存在 $x \in [a, b]$，使得要么 (i) $x \in A$ 且 $x \in [c, d] \subset U_x$，要么 (ii) $x \in V$ 且 $x \in [c, d] \subset V$，则区间 $[c, d]$ 是 $\mathcal{C}$ 的一个成员。
>
> 注意，类型 (i) 的区间可以含有 $V$ 中的点，但类型 (ii) 的区间不能含有 $A$ 中的点。图 4.2 展示了这两类区间的例子。在该图中，$[c, d] \subset U_x$ 是 $\mathcal{C}$ 中类型 (i) 的区间；$[c', d'] \subset V$ 是 $\mathcal{C}$ 中类型 (ii) 的区间。
>
> 显然 $\mathcal{C}$ 构成 $[a, b]$ 的一个库赞覆盖。由库赞引理，我们推知存在一个分割（partition）$a = x_0 < x_1 < \cdots < x_n = b$，使得对 $i = 1, \ldots, n$ 有 $[x_{i-1}, x_i] \in \mathcal{C}$。区间 $[x_{i-1}, x_i]$ 中每一个要么包含在 $V$ 中（此时它与 $A$ 不相交），要么包含在某个成员 $U_i \in U$ 中。现在我们"丢弃"分割中那些只含 $V$ 中点的区间，其余闭区间的并集将覆盖整个 $A$。这个有限族中的每个区间都包含在覆盖 $U$ 的某个开区间 $U$ 中。更精确地说，设
>
> ```math
> S = \{i : 1 \leq i \leq n \text{ 且 } [x_{i-1}, x_i] \subset U_i\}.
> ```
>
> 于是
>
> ```math
> A \subset \bigcup_{i \in S} [x_{i-1}, x_i] \subset \bigcup_{i \in S} U_i,
> ```
>
> 因此集合 $\{U_i : i \in S\}$ 就是 $A$ 所需的子覆盖（subcover）。$\square$

---


<!-- page 186: 书页 170, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 170 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.170</span>

---

> **证明（续）。** 为了证明逆命题（converse），我们必须证明：若 $A$ 无界，或 $A$ 不闭，则存在 $A$ 的一个不含有限子覆盖的开覆盖。首先假设 $A$ 无界。考虑开区间族
>
> ```math
> U = \{(-n, n) : n \in \mathbb{N}\}.
> ```
>
> 显然 $U$ 是 $A$ 的一个开覆盖（实际上它是整个 $\mathbb{R}$ 的开覆盖）。但同样显然的是，$U$ 不包含 $A$ 的有限子覆盖（finite subcover），因为一个有限子覆盖只会覆盖有界集，而我们已假设 $A$ 无界。
>
> 现在假设 $A$ 不闭。那么 $A$ 有一个不属于 $A$ 的聚点（point of accumulation）$z$。考虑开区间族
>
> ```math
> U = \left\{ \left(-\infty, z - \frac{1}{n}\right) : n \in \mathbb{N} \right\} \cup \left\{ \left(z + \frac{1}{n}, \infty\right) : n \in \mathbb{N} \right\}.
> ```
>
> 显然 $U$ 是 $A$ 的一个开覆盖（实际上它是整个 $\mathbb{R} \setminus \{z\}$ 的开覆盖）。但同样显然的是，$U$ 不包含 $A$ 的有限子覆盖：因为一个有限子覆盖对某个小的正数 $c$ 而言，不包含区间 $(z - c, z + c)$ 中的任何点；然而由于 $z$ 是 $A$ 的聚点，这个区间必定含有 $A$ 的无穷多个点。$\square$

---

我们再一次回到示例定理（sample theorem），它展示了如何用一个局部性质（local property）来证明一个全局条件（global condition）；这一次所用的工具是海涅-博雷尔紧性论证（compactness argument）。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理**</span> 设函数 $f$ 在闭且有界集 $E$ 的每一点处局部有界（locally bounded）。则 $f$ 在整个集合 $E$ 上有界。

---

> **证明（海涅-博雷尔紧性论证）。** 由于 $f$ 在 $E$ 的每一点处局部有界，所以对每个 $x \in E$，存在一个包含 $x$ 的开区间 $U_x$ 以及一个正数 $M_x$，使得对所有 $t \in U_x \cap E$ 都有 $|f(t)| < M_x$。令 $U = \{U_x : x \in E\}$。则 $U$ 是 $E$ 的一个开覆盖。由海涅-博雷尔定理，存在 $\{U_{x_1}, U_{x_2}, \ldots, U_{x_n}\}$，使得
>
> ```math
> E \subset U_{x_1} \cup U_{x_2} \cup \cdots \cup U_{x_n}.
> ```
>
> 令 $M = \max\{M_{x_1}, M_{x_2}, \ldots, M_{x_n}\}$。设 $x \in E$。则存在 $i$（$1 \leq i \leq n$）使得 $x \in U_{x_i}$。由于 $|f(x)| \leq M_{x_i} \leq M$，我们得出结论：$f$ 在 $E$ 上有界。$\square$

---

在本定理的证明中，我们能把 $U$ 缩减为有限子覆盖，这一点至关重要。你或许想用定义在 $(0, 1]$ 上的函数 $f(x) = 1/x$ 来体会这句话的含义。

---


<!-- page 187: 书页 171, §4.5 Compactness Arguments（紧性论证） -->
> <span style="color:#7f8c8d;"> p 171 ｜ §4.5 Compactness Arguments（紧性论证）</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.171</span>

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.5.5 Compact Sets（紧集）</span>


---


> <span style="color:#1e8449;">**[note] Note（译者注）——紧性论证的统一视角：局部 → 全局**</span>
>
> TBB §4.5 用四种不同的紧性论证（Bolzano-Weierstrass 子列、Cantor 交集、Cousin 分割、Heine-Borel 开覆盖）反复证明同一个样本定理——"局部有界 $\implies$ 全局有界"。这不是啰嗦，而是一种刻意的教学设计。四种论证共享同一个底层逻辑结构：（1）在每一点 $x$ 处有一个局部条件（如存在 $(x-\delta_x, x+\delta_x)$ 使 $f$ 有界）；（2）这些局部邻域构成某种"覆盖"；（3）紧性保证可以从这个无限的局部信息中提取出**有限**的全局结论。
>
> 把这四种论证并排来看：
>
> | 论证类型 | 覆盖形式 | 归约手段 |
> |---------|---------|---------|
> | Bolzano-Weierstrass | 序列中每项对应一个局部有界区间 | 选取收敛子列，极限点处的局部界覆盖整个尾部 |
> | Cantor 交集 | 二分收缩的闭区间套 | 交集非空，交集中的唯一点处的局部界导出矛盾 |
> | Cousin 引理 | "充分小"闭区间构成的库赞覆盖 | 提取 $[a,b]$ 的一个有限分割 |
> | Heine-Borel | 每个 $x$ 对应一个开区间 $U_x$ | 提取有限子覆盖，取最大的 $M_{x_i}$ |
>
> TBB 在 §4.5.5 指出，在 $\mathbb{R}$ 上这四种方法等价，但在更一般的空间中，Heine-Borel 版本被选为紧集的"正式"定义。这个设计决策的深层原因是：开覆盖定义不依赖于"序列"概念（这使它在不可度量化的拓扑空间中也能工作）——但作为初学者，在 $\mathbb{R}$ 上把四种论证都走一遍，能帮你建立对"紧性"的肌肉记忆。

到目前为止，我们已经见识过一大批被称为紧性论证（compactness arguments）的技巧，它们可以应用于既闭又有界的集合。现在我们为这类集合引入现代术语。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**定义 4.34**</span>：一个实数集合 $E$ 若具有下列任一等价性质，则称它是紧集（compact set）：


---


> <span style="color:#1e8449;">**[note] Note（译者注）——三种等价定义：同一概念的三张面孔**</span>
>
> TBB 定义 4.34 将紧集的三种刻画并列：闭且有界、（任意序列有收敛子列）、（任意开覆盖有有限子覆盖）。这三者在 $\mathbb{R}$ 中等价，但在更一般的度量空间中则不然。Colding 教授在 V14 中给出了一个生动的反例：在连续函数空间 $C[0,1]$ 上配备上确界范数（sup norm），闭单位球 $\{f: \|f\|_\infty \le 1\}$ 既是闭的又是有界的，却**不是**紧的——因为你可以构造一列"尖峰函数" $f_n$（在 $[0,1/n]$ 上为 $1$、在 $[1/(n+1),1]$ 上为 $0$、中间线性过渡），满足 $\|f_n\|_\infty = 1$ 但任意两个 $f_n$ 之间的距离为 $1$，不存在收敛子列。🎥 他总结道："它是闭的，它是有界的，但它不是紧致的"（"It is closed, it is bounded, but it is not compact"）。
>
> 对于智能科学专业的学生，这里有一个值得品味的连接：**紧性本质上是一种"有限化"工具**——无论覆盖多大、序列多长，紧性保证你可以从中提取出"有限个代表"。这与 CSAPP §6.2–§6.5 中缓存局部性（cache locality）的精神遥相呼应：无穷的数据流中，程序只利用"工作集"（working set）的有限子集就能高效运行。紧集正是数学中的"工作集"——局部性质在紧集上可以被有限覆盖提升为全局性质，正如局部数据在缓存中被提取为有限的工作集。

1. $E$ 是闭的且有界的。

2. $E$ 具有波尔查诺-魏尔斯特拉斯性质（Bolzano-Weierstrass property）。

3. $E$ 具有海涅-博雷尔性质（Heine-Borel property）。

---

在比实数直线更一般的空间中，闭、有界、收敛数列以及开覆盖（open cover）这些概念都可能存在各自的类似物（analogue）。因此，闭集与有界集、波尔查诺-魏尔斯特拉斯性质以及海涅-博雷尔性质也都可以有相应的类似物。在这些更一般的空间中，上述三个性质并不总是等价的，而在那里通常被选作紧集定义的正是海涅-博雷尔性质。即便如此，透彻理解实数直线上紧性论证，仍是通往其他场合中这些深入而重要思想的上佳入门。

如果我们回到样本定理（sample theorem），那么现在可以看到，或许最好用紧集的语言来表述它：

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理（样本定理的紧集表述）**</span> 假设 $E$ 是紧集。那么每一个在 $E$ 上局部有界（locally bounded）的函数 $f: E \to \mathbb{R}$ 都在整个集合 $E$ 上有界。反过来，如果每一个在 $E$ 上局部有界的函数 $f: E \to \mathbb{R}$ 都在整个集合 $E$ 上有界，那么 $E$ 必定是紧集。

---

在实分析中，此类定理有许多。紧集这一概念精确刻画了诸多局部条件究竟在何种时候能够产生全局性的结论。

---

> <span style="color:#7f8c8d;">本页下方为习题区（Exercises 区，书页 p.171），按约定保留英文原文，不收录。</span>

---


<!-- page 188: 书页 172, §4.5 Compactness Arguments（紧性论证）, Problems -->
> <span style="color:#7f8c8d;"> p 172 ｜ §4.5 Compactness Arguments（紧性论证）, Problems</span>

> <span style="color:#7f8c8d;">TBB §4.5, p.172</span>

---

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.172），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.6 Countable Sets（可数集）</span>


---


> <span style="color:#1e8449;">**[note] Note（译者注）——Cantor 对角线法：一个"不是清单"的构造**</span>
>
> 定理 4.35(3) 断言"任何区间都不是可数的"。其标准证明是 Cantor 对角线法（the Cantor diagonal argument），TBB 没有在正文中展开——可能因为它已经在 §2.3 讨论过。但这里值得回顾这个论证的核心结构，因为它是一种极其通用的"不可能性"证明模板。假设 $(0,1)$ 中的实数可以列成清单 $x_1, x_2, x_3, \ldots$，每个 $x_n$ 写成十进制小数展开 $0.d_{n1}d_{n2}d_{n3}\ldots$。现在沿对角线取 $d_{11}, d_{22}, d_{33}, \ldots$，然后构造一个新数 $y$，其第 $n$ 位小数与 $d_{nn}$ 不同。$y$ 不在清单中——因为对每个 $n$，$y$ 与 $x_n$ 在第 $n$ 位小数不同。这个论证的本质是**自指**（self-reference）：构造一个"故意与清单中每一项都不同"的对象。
>
> 在计算机科学中，这个论证的思想直接导向可计算性理论中的停机问题不可判定性证明（Turing 1936），也出现在 Gödel 不完备定理的证明（Gödel 1931）和集合论中的 Russell 悖论里。你如果学过 6.042J 中关于可数 / 不可数集合的讨论，应该对这个论证有印象——它不仅是实分析的基石，也是整个数学基础（foundations of mathematics）的基石。

<!-- page 189: 书页 173, §4.6 Countable Sets（可数集） -->
> <span style="color:#7f8c8d;"> p 173 ｜ §4.6 Countable Sets（可数集）</span>

> <span style="color:#7f8c8d;">TBB §4.6, p.173</span>

> <span style="color:#7f8c8d;">页首为 §4.5 习题区（Exercises 4.5.16–4.5.21，书页 p.173），按约定保留英文原文，不收录。</span>

---

<span style="color:#2471a3;">**[text]**</span> 作为本章讨论集合性质的一部分，让我们回顾一种特殊的集合性质，它与集合的拓扑性质（topological properties）无关，而与集合的"大小"（size）有关。我们可以把集合分为有限集（finite sets）与无限集（infinite sets）。那么我们又该如何把无限集进一步划分为"大的"与"更大的"无限集呢？

---

<span style="color:#2471a3;">**[text]**</span> 在 2.3 节讨论数列（sequences）时，我们已经做过这件事。（如果你当时跳过了那一节，那么现在正是回头补读的好时机。）若一个无限集 $E$ 具有如下性质：$E$ 的元素可以写成一张清单（list），亦即写成一个数列

```math
e_1, e_2, e_3, \ldots, e_n, \ldots,
```

那么该集合就称为可数集（countable set）。

---

> <span style="color:#2471a3;">**[note]**</span> 原文注意（Note）：这一性质与本章所遇到的其他集合性质并无特别关联；它是对集合进行分类的另一种、且截然不同的方式。

---


<!-- page 190: 书页 174, §4.6 Countable Sets（可数集） -->
> <span style="color:#7f8c8d;"> p 174 ｜ §4.6 Countable Sets（可数集）</span>

> <span style="color:#7f8c8d;">TBB §4.6, p.174</span>

<span style="color:#2471a3;">**[text]**</span> 下列性质回顾了我们对可数集的理解。请记住：空集（the empty set）、任何有限集、以及任何可以列出的无限集，都称为可数集。而一个无法列出的无限集，则称为不可数集（uncountable set）。

---

<span style="color:#2471a3;">**[theorem]**</span> <span style="color:#c0392b">**定理 4.35：**</span> 可数集具有下列性质：


---


> <span style="color:#1e8449;">**[note] Note（译者注）——可数性与 6.042J：从"计数"到"不可数"**</span>
>
> TBB §4.6 对可数集的讨论非常简洁，只列出了三个性质——但当你把它们和 6.042J 离散数学中"可数无限"的定义放在一起，会看到一个漂亮的图景。6.042J 中可数集的定义是"与 $\mathbb{N}$ 之间存在双射"，等价于 TBB 中"元素可以写成一张清单"。性质 (1)「可数集的任何子集都是可数的」本质上是说：如果你有一张清单，从中划掉一些条目，剩下的仍然可以按原顺序排成清单。性质 (2)「一列可数集的并集是可数的」则是经典的"对角线枚举"论证——$\mathbb{Q}$ 可数这一事实正是由此推出（把有理数按分子分母排成二维表格，沿对角线枚举）。性质 (3)「任何区间都不是可数的」——这直接等价于 Cantor 的对角线论证——$\mathbb{R}$ 是不可数的。
>
> 这里有一个重要的**脚手架连接**：你在 CSAPP 第 2 章学过的浮点数表示（IEEE 754）——32 位浮点数只有 $2^{32}$ 种（约 40 亿），是个有限集，自然可数。但数学分析中讨论"所有实数"时，面对的是真正的连续统（continuum）——一个不可数集。从离散的浮点数世界跨入连续的实分析世界，可数 / 不可数的分野正是理解这种"跨越"的第一把钥匙。

1. 可数集的任何子集都是可数的。
2. 一列可数集的并集是可数的。
3. 任何区间都不是可数的。

---

> <span style="color:#7f8c8d;">本页下半部分为习题区（Exercises 4.6.1–4.6.10，书页 p.174），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">4.7 Challenging Problems for Chapter 4（第 4 章挑战性问题）</span>

<!-- page 191: 书页 175, §4.7 Challenging Problems for Chapter 4（第 4 章挑战性问题）, Problems -->
> <span style="color:#7f8c8d;"> p 175 ｜ §4.7 Challenging Problems for Chapter 4（第 4 章挑战性问题）, Problems</span>

> <span style="color:#7f8c8d;">TBB §4.7, p.175</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.175），按约定保留英文原文，不收录。</span>

---


<!-- page 192: 书页 176, §4.7 Challenging Problems for Chapter 4（第 4 章挑战性问题）, Problems -->
> <span style="color:#7f8c8d;"> p 176 ｜ §4.7 Challenging Problems for Chapter 4（第 4 章挑战性问题）, Problems</span>

> <span style="color:#7f8c8d;">TBB §4.7, p.176</span>

> <span style="color:#7f8c8d;">本页为习题区（Exercises 区，书页 p.176），按约定保留英文原文，不收录。</span>

---

<!-- page 193: 书页 177, §4.7 Challenging Problems for Chapter 4, Notes（第 4 章注释） -->
> <span style="color:#7f8c8d;"> p 177 ｜ §4.7 Challenging Problems for Chapter 4, Notes（第 4 章注释）</span>

> <span style="color:#7f8c8d;">TBB §4.7, p.177 —— 本页为第 4 章 NOTES（习题答案区，书页 p.177），按约定保留英文原文，不收录。</span>

---

<!-- page 194: 书页 178, §4.7 Challenging Problems for Chapter 4, Notes（第 4 章注释） -->
> <span style="color:#7f8c8d;"> p 178 ｜ §4.7 Challenging Problems for Chapter 4, Notes（第 4 章注释）</span>

> <span style="color:#7f8c8d;">TBB §4.7, p.178 —— 本页为第 4 章 NOTES（习题答案区，书页 p.178），按约定保留英文原文，不收录。</span>

---

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">Chapter 5 Continuous Functions（连续函数）</span>

<!-- page 195: 书页 179, §5.1 Introduction to Limits（极限导论） -->
> <span style="color:#7f8c8d;"> p 179 ｜ §5.1 Introduction to Limits（极限导论）</span>

> <span style="color:#7f8c8d;">TBB §5.1, p.179</span>

## <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">5.1 Introduction to Limits（极限导论）</span>

函数极限（limit of a function）$\lim_{x\to x_0} f(x)$ 的定义在微积分课程中已经给出，但在许多课堂中并未深入探讨。
极限的计算饶有趣味且不乏挑战，但对于实分析（real analysis）课程而言，我们必须掌握定义本身，并推出它的种种推论。

---

我们的视角比大多数微积分教材的视角更为宽泛。
在那里，为了定义极限，通常坚持要求函数 $f$ 至少在包含点 $x_0$ 的某个区间 $(x_0 - \delta, x_0 + \delta)$ 上有定义（$x_0$ 本身可能除外）。
在这里，我们必须允许函数 $f$ 只定义在某个集合 $E$ 上，并研究那些距 $E$ 不太遥远的点 $x_0$ 处的极限。
我们不坚持要求 $x_0$ 属于 $f$ 的定义域（domain），但确实要求它「足够接近」。
这一要求用第 4 章的语言来表达。
我们必须要求 $x_0$ 是 $E$ 的聚点（point of accumulation）。

---

除了这个关于函数定义域的细节之外，我们使用的定义就是微积分中通常的 ε-δ 定义（epsilon-delta definition）。
熟悉第 2 章数列极限（sequence limit）定义的读者，掌握这一定义应毫无困难。
它的一般形式与数列的 ε-N 定义几乎相同，许多证明也运用了类似的思想。

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">5.1.1 Limits (ε-δ Definition)（极限（ε-δ 定义））</span>

数列极限 $\lim_{n\to\infty} s_n$ 的定义，使「当 $n$ 足够大时 $s_n$ 任意接近 $L$」这一陈述变得精确。
与之类似，函数极限 $\lim_{x\to x_0} f(x)$ 的定义意在使「当 $x$ 足够接近 $x_0$ 时 $f(x)$ 任意接近 $L$」这一陈述变得精确。
定义的一个特征必须是：将点 $x_0$ 处的取值排除在考虑之外；它应当与极限的值无关。
$f(x_0) = L$ 是有可能的（甚至很可能会如此），但这一等式成立与否，不应对极限的存在产生任何影响。

---

于是定义呈现为如下形式。
要求 $x_0$ 是 $E$ 的聚点，乍看之下也许显得奇怪，但我们将看到，为了使定义具有意义，这一要求是必需的。

---


<!-- page 196: 书页 180, §5.1 Introduction to Limits（极限导论） -->
> <span style="color:#7f8c8d;"> p 180 ｜ §5.1 Introduction to Limits（极限导论）</span>

> <span style="color:#7f8c8d;">TBB §5.1, p.180</span>

（接上页 p.179）……没有这一聚点要求，任何数都会成为极限，极限理论也就毫无用处了。

---

<span style="color:#2471a3;">**[figure]**</span> **图 5.1（Figure 5.1）**：ε-δ 极限定义的图解（graphical interpretation）。

> 图中绘出函数 $f$ 的图像，并标注纵坐标 $L+\varepsilon$、$L$、$L-\varepsilon$ 与横坐标 $x-\delta$、$x$、$x+\delta$，直观展示了极限定义所涉及的「$\varepsilon$-带」与「$\delta$-带」。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**定义 5.1（极限）**</span>


---


> <span style="color:#1e8449;">**[note] Note（译者注）——ε-δ 的第一性原理："控制"而非"计算"**</span>
>
> ε-δ 定义让初学者困惑的常见原因是：他们把定义当成了"求极限的算法"。然而这个定义从不告诉你极限是多少——$L$ 是你**猜测**出来的候选值，定义只负责**验证**这个猜测是否正确。TBB 原文在 §5.1 开头说得非常直白："极限的计算饶有趣味且不乏挑战，但对于实分析课程而言，我们必须掌握定义本身，并推出它的种种推论。"（"The computation of limits is amusing and challenging but for a course in real analysis we must master the definition itself and deduce its consequences."）
>
> 从第一性原理的角度，ε-δ 定义刻画的是**一种"对抗性游戏"**：对手任意给定误差容限 $\varepsilon$（无论多小），你都必须回应一个 $\delta$，使得在 $x_0$ 的 $\delta$-邻域内（$x_0$ 本身除外），函数值偏离 $L$ 不超过 $\varepsilon$。注意这里的关键词是"任意"——一个 $\varepsilon$ 对应一个 $\delta$，$\delta$ 通常依赖于 $\varepsilon$（这也是为什么我们写 $\delta(\varepsilon)$）。TBB 在 §2.4 中的序列极限定义（ε-N 定义）正是这一思想的特例：$n \to \infty$ 时，你控制的是 $n$ 的"大"；$x \to x_0$ 时，你控制的是 $x$ 与 $x_0$ 的"近"。两种控制的逻辑结构完全同构——这一观察正是理解 §5.1.2 中两种定义等价的基础。

设 $f: E \to \mathbb{R}$ 是以 $E$ 为定义域（domain）的函数，并设 $x_0$ 是 $E$ 的聚点（point of accumulation）。则我们记

```math
\lim_{x\to x_0} f(x) = L,
```

若对每个 $\varepsilon > 0$ 都存在某个 $\delta > 0$，使得只要 $x$ 是 $E$ 中异于 $x_0$ 且满足 $|x - x_0| < \delta$ 的点，就有

```math
|f(x) - L| < \varepsilon .
```

---

> <span style="color:#2471a3;">**[note]**</span> 原文注意（Note）：关于 $x$ 的条件可以写成
>
> ```math
> 0 < |x - x_0| < \delta,
> ```
>
> 或者写成
>
> ```math
> x \in (x_0 - \delta, x_0 + \delta), \quad x \ne x_0,
> ```
>
> 或者再写成
>
> ```math
> x_0 - \delta < x < x_0 + \delta, \quad x \ne x_0 .
> ```
>
> 在这里，排除 $x = x_0$ 应当被视为一个优点。我们要求某个不等式对满足某一条件的所有 $x$ 成立，而允许不必检验 $x = x_0$。当 $x = x_0$ 时 $|f(x) - L| < \varepsilon$ 也可能碰巧成立，但这与定义无关。例如，你们会记得，用来定义导数（derivative）的极限
>
> ```math
> f'(x_0) = \lim_{x\to x_0} \frac{f(x) - f(x_0)}{x - x_0}
> ```
>
> 必须要求排除 $x = x_0$ 处的取值；当 $x = x_0$ 时该表达式没有定义。

---

该定义的图解参见图 5.1。
在图中，展示了一个特定的 $\varepsilon$ 值，并且针对该值，图给出了一个可行的 $\delta$ 的选择。
任何更小的 $\delta$ 值也都同样可行。
然而，定义要求对每个正数 $\varepsilon$ 都做到这一点，而图本身无法传达这一要求。

---


<!-- page 197: 书页 181, §5.1 Introduction to Limits（极限导论） -->
> <span style="color:#7f8c8d;"> p 181 ｜ §5.1 Introduction to Limits（极限导论）</span>

> <span style="color:#7f8c8d;">TBB §5.1, p.181</span>

---

现在我们给出一些示例，说明如何直接从定义出发证明极限的存在性。这些示例应被视为理解定义本身的练习。我们很少会用定义去计算一个极限，通常也无需用定义去验证极限；我们将用定义去建立一套理论，由这套理论替我们验证极限。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">**例 5.2（Example 5.2）**</span>：任何函数 $f(x) = ax + b$ 都有易于预测的极限

```math
\lim_{x \to x_0} f(x) = \lim_{x \to x_0}(ax + b) = ax_0 + b.
```

如果你画出与图 5.1（Figure 5.1）类似的图形，就很容易看出 $\delta$ 的选取受直线 $y = ax + b$ 斜率的制约。斜率越陡，与 $\varepsilon$ 相比，$\delta$ 就不得不取得越小。

让我们以线性函数 $f(x) = 10x - 11$ 为例来实践一下。我们预期

```math
\lim_{x \to 5}(10x - 11) = 10(5) - 11 = 39.
```

我们来证明这一点。我们需要一个条件，保证表达式 $|(10x - 11) - 39|$ 小于 $\varepsilon$。稍作运算即可将其化为

```math
|(10x - 11) - 39| = |10x - 50| = |10|\,|x - 5|.
```

现在很清楚，如果我们坚持 $|x - 5| < \varepsilon/10$，就会有

```math
|(10x - 11) - 39| < \varepsilon.
```

这就完成了证明。不过，更好的写法是把它表述得更加直截了当——虽然掩盖了我们当初的思路，却能更简洁地直达证明的要点：

> 令 $\varepsilon > 0$，取 $\delta = \varepsilon/10$。则对所有满足 $|x - 5| < \delta$ 的 $x$，都有 $|(10x - 11) - 39| = |10|\,|x - 5| < 10\delta = \varepsilon$。按定义，$\lim_{x \to 5}(10x - 11) = 39$，恰如所愿。

细心的读者会看出，我们这段简短证明中把 $\delta$ 取为 $\varepsilon/10$ 是经过一番计算才得出的，并非凭灵感写下的第二句话。$\blacksquare$

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">**例 5.3（Example 5.3）**</span>：让我们用定义来验证

```math
\lim_{x \to x_0} x^2
```

的存在性。同样地，定义并没有给出任何如何计算该极限的提示；它只能用于验证一个极限命题的正确性。为简单起见，让我们证明 $\lim_{x \to 3} x^2 = 9$。我们需要一个条件，保证表达式 $|x^2 - 9|$ 小于 $\varepsilon$。稍作运算即可将其化为

```math
|x^2 - 9| = |x - 3|\,|x + 3|.
```

---


<!-- page 198: 书页 182, §5.1 Introduction to Limits（极限导论） -->
> <span style="color:#7f8c8d;"> p 182 ｜ §5.1 Introduction to Limits（极限导论）</span>

> <span style="color:#7f8c8d;">TBB §5.1, p.182</span>

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">**例 5.3（Example 5.3）·续**</span>

如果我们坚持

```math
|x - 3| < \varepsilon/M,
```

其中 $M$ 大于 $|x + 3|$ 的任何可能取值，那么我们就会得到 $|x^2 - 9| < \varepsilon$，正如我们所需要的那样。可是 $|x + 3|$ 究竟能有多大？如果我们记得自己只关心接近 3 的 $x$ 值（而非巨大的 $x$ 值），那么这个数并不会太大。例如，若 $x$ 始终保持在 $(2, 4)$ 之内，则 $|x + 3| < 7$。这些计算已足以让我们写出一份证明。

> 令 $\varepsilon > 0$。取 $\delta$ 为 $\varepsilon/7$ 与 $1$ 中较小者（即 $\delta = \min\{\varepsilon/7, 1\}$）。于是若 $|x - 3| < \delta$，则可推出 $|x + 3| = |x - 3 + 6| \leq |x - 3| + 6 < 7$，从而 $|x^2 - 9| = |x - 3|\,|x + 3| < 7|x - 3| < 7(\varepsilon/7) = \varepsilon$。按定义，$\lim_{x \to 3} x^2 = 9$，恰如所愿。

最终写成的证明更简短，也省去了我们刚才走过的全部铺垫性步骤。$\blacksquare$


---


> <span style="color:#1e8449;">**[note] Note（译者注）——"乘积因子控制"：处理非线性项的 ε-δ 模板**</span>
>
> 例 5.3 的核心技巧在于处理 $|x^2 - 9| = |x - 3| \cdot |x + 3|$。如果 $|x+3|$ 是一个固定常数，那么取 $\delta = \varepsilon / |x+3|$ 就结束了——问题在于 $|x+3|$ 本身依赖于 $x$。TBB 的策略是：先把 $x$ 限制在一个已知范围内（$\delta \le 1$ 保证 $x \in (2,4)$），在此范围内 $|x+3| < 7$——$7$ 成为一个**与 $x$ 无关的常数上界**；然后取 $\delta = \min\{\varepsilon/7, 1\}$ 同时满足两个约束。这个策略可以提炼为一个通用模板：**当你需要控制 $|f(x) - L| = |x - x_0| \cdot g(x)$ 时，先用 $\delta$ 的一部分额度（如 $\delta \le 1$）把 $g(x)$ 限制在一个有界范围内，再用剩下的额度匹配 $\varepsilon$。**
>
> 注意 TBB 在书写最终证明时特意采用了"倒装"风格：先给出 $\delta = \min\{\varepsilon/7, 1\}$，然后验证它可行——这种写法"掩盖了我们当初的思路，却能更简洁地直达证明的要点"。这是一种常见的数学写作惯例：证明以"干净的逻辑链"呈现，但读者需要自己去逆推背后的探索过程。学习实分析的一个重要环节就是学会"反向阅读"这类证明——从"$\delta = \min\{\varepsilon/7, 1\}$"逆推出作者当初是如何想到这个取值的。

---

尽管有上述这些例子，而且像本书这样的基础课程确实需要演练类似的例题，我们这一定义的主要目标仍在于建立一套极限理论，使它能够用来论证其他的计算方法，并导向新的发现。不过，在有些场合，我们仍必须回到定义本身，去处理不寻常的情形。

---

> <span style="color:#7f8c8d;">本页下方为习题区（Exercises 区，书页 p.182，5.1.1–5.1.6），按约定保留英文原文，不收录。</span>

---


<!-- page 199: 书页 183, §5.1 Introduction to Limits（极限导论） -->
> <span style="color:#7f8c8d;"> p 183 ｜ §5.1 Introduction to Limits（极限导论）</span>

> <span style="color:#7f8c8d;">TBB §5.1, p.183</span>

> <span style="color:#7f8c8d;">本页上半为习题区（Exercises 5.1.7–5.1.12，书页 p.183），按约定保留英文原文、不收录；下半为 §5.1.2 正文，翻译如下。</span>

---

### <span style="color:#2471a3;">**[section]**</span><span style="color:#c0392b">5.1.2 Limits (Sequential Definition)（极限：序列式定义）</span>

函数极限理论（theory of function limits）可以归约为序列极限理论（theory of sequence limits）。这是数学中颇为常用的一种手法。某些新理论往往可以归约为旧理论。由于旧理论已经具备在新主题中构造证明所需的全部工具，这使得许多结论的证明变得容易。如果我们的目标仅仅是证明极限的全部性质，那么这足以让我们跳过 ε-δ 证明（ε-δ proofs）。但正因我们想在这门基础课程（elementary course）中学习分析的种种方法，我们便不能回避学习使用 ε-δ 论证（ε-δ arguments）。即使如此，这仍是一个值得我们利用的有趣工具。我们可以调用既有的序列经验，去发现关于函数极限的新事实。

---

<span style="color:#2471a3;">**[definition]**</span> <span style="color:#00838f">**定义 5.4（极限）**</span> 设 $f: E \to \mathbb{R}$ 是以 $E$ 为定义域（domain）的函数，并设 $x_0$ 是 $E$ 的一个聚点（point of accumulation）。若对 $E$ 中满足 $e_n \neq x_0$、且当 $n \to \infty$ 时 $e_n \to x_0$ 的每一序列 $\{e_n\}$，都有

```math
\lim_{n\to\infty} f(e_n) = L,
```

则记

```math
\lim_{x\to x_0} f(x) = L.
```

---

> <span style="color:#2471a3;">**[note]**</span> 原文注意（Note）：若 $x_0$ 不是 $E$ 的聚点，那么 $E$ 中就不存在这样的序列 $\{e_n\}$——满足对所有 $n$ 都有 $e_n \neq x_0$、且当 $n \to \infty$ 时 $e_n \to x_0$。因此，这再次成为我们极限定义中的一个本质要素。

---


<!-- page 200: 书页 184, §5.1 Introduction to Limits（极限导论） -->
> <span style="color:#7f8c8d;"> p 184 ｜ §5.1 Introduction to Limits（极限导论）</span>

> <span style="color:#7f8c8d;">TBB §5.1, p.184</span>

---

在使用这一定义之前，我们需要先确立它与 ε-δ 定义（ε-δ definition）是等价的。我们现在就来证明这一点。

> **证明（定义 5.1 与定义 5.4 等价）**：首先按定义 5.1 假设 $\lim_{x\to x_0} f(x) = L$，并设 $\{e_n\}$（其中 $e_n \neq x_0$）是 $f$ 的定义域中收敛到 $x_0$ 的点的序列。任取 $\varepsilon > 0$。则必存在正数 $\delta$，使得当 $0 < |x - x_0| < \delta$ 时 $|f(x) - L| < \varepsilon$。又因 $e_n \to x_0$ 且 $e_n \neq x_0$，故存在正整数 $N$，使得对所有 $n \geq N$ 都有 $0 < |e_n - x_0| < \delta$。把这两点合起来，我们便发现当 $n \geq N$ 时 $|f(e_n) - L| < \varepsilon$。这证明了 $\{f(e_n)\}$ 收敛于 $L$，从而验证了定义 5.1 蕴含定义 5.4。


---


> <span style="color:#1e8449;">**[note] Note（译者注）——"反证构造序列"：ε-δ → 序列的证明模板**</span>
>
> 等价性证明中，$\varepsilon$-$\delta \Rightarrow$ 序列方向是直接的：给定任意序列 $e_n \to x_0$，用 $\delta$ 匹配 $\varepsilon$、用 $N$ 匹配 $\delta$，链条为 $\varepsilon \to \delta \to N$。真正精巧的是反方向（序列 $\Rightarrow$ $\varepsilon$-$\delta$）——它的证明策略可以命名为**"反证构造序列"**：假设 $\varepsilon$-$\delta$ 定义**不**成立，即存在某个"顽固的"$\varepsilon_0 > 0$，对每个 $\delta = 1/n$ 都能找到反例 $x_n$（满足 $0 < |x_n - x_0| < 1/n$ 但 $|f(x_n) - L| \ge \varepsilon_0$），从而构造出一个收敛到 $x_0$ 但函数值不收敛到 $L$ 的序列——与序列定义矛盾。
>
> 这里隐藏着一个微妙之处：构造序列 $x_n$ 时，对每个 $n$ 你都需要"选择"一个满足条件的点——这使用了**可数选择公理**（Axiom of Countable Choice）。在实数分析的初等课程中，我们默认这种选择是合法的，但在更严格的集合论基础中，这一点值得注意。TBB 没有强调这个细节，因为它对初学者不重要——但如果你以后接触构造性数学（constructive mathematics）或选择公理的讨论，回想这里的构造会很有帮助。
>
> 🎥 Colding 教授在 V13 中讲解闭集的序列刻画时，使用了完全相同的"反证构造序列"策略："假设补集不是开集……那么对每个 $n$，你可以选择一个 $x_n$……这意味着 $x_n$ 收敛于 $x$"（"if this is not the case, then for each n... pick an $x_n$... this implies that $x_n$ converges to $x$"）。这种从"命题不成立"中榨取出一个序列来制造矛盾的手法，是实分析中最常用的证明模板之一——建议刻意练习并内化。
>
> 反过来，假设按定义 5.1，$L$ 不是 $f(x)$ 当 $x \to x_0$ 时的极限。我们必须找出 $f$ 的定义域中收敛到 $x_0$ 的点的序列 $\{e_n\}$，使得 $f(e_n)$ 不收敛于 $L$。因为 $L$ 不是极限，所以必存在某个 $\varepsilon_0 > 0$，使得对任何 $\delta > 0$，在 $f$ 的定义域中都存在满足 $0 < |x - x_0| < \delta$ 的点 $x$，而不等式 $|f(x) - L| < \varepsilon_0$ 却告失败。将此应用于 $\delta = 1, \frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \ldots$，我们得到定义域中的点列 $x_n$，满足 $0 < |x_n - x_0| < \frac{1}{n}$，同时 $|f(x_n) - L| \geq \varepsilon_0$。这正是我们所要的序列，因为 $\{f(x_n)\}$ 不可能收敛于 $L$。于是我们证明了定义 5.4 蕴含定义 5.1。$\square$

---

由于这两个定义等价，我们在讨论极限时，既可以使用序列论证（sequential argument），也可以使用 ε-δ 论证（ε-δ argument）。

---

<span style="color:#2471a3;">**[example]**</span> <span style="color:#c0392b">**例 5.5（Example 5.5）**</span> 假设我们希望证明 $\lim_{x\to x_0} f(x) = L$ 蕴含 $\lim_{x\to x_0} \sqrt{f(x)} = \sqrt{L}$。我们当然可以把这转化为 ε-δ 陈述，但这会使我们陷入一些令人不快的不等式运算。或者，我们也可以换一种方式来看：需要证明的是，若已知 $f(x_n) \to L$，则可推出 $\sqrt{f(x_n)} \to \sqrt{L}$。而在研究序列极限（sequence limits）时，我们确实已经研究过这类问题（习题 2.4.16）。$\blacksquare$


---


> <span style="color:#1e8449;">**[note] Note（译者注）——序列定义的实用价值：旧理论承载新问题**</span>
>
> 例 5.5 是"序列定义简化证明"的最佳示范。要证明 $\lim_{x \to x_0} f(x) = L \implies \lim_{x \to x_0} \sqrt{f(x)} = \sqrt{L}$，如果直接用 ε-δ，你需要处理 $|\sqrt{f(x)} - \sqrt{L}|$ 的不等式——这涉及有理化分母 $\frac{|f(x)-L|}{\sqrt{f(x)} + \sqrt{L}}$，繁琐且容易出错。而使用序列定义，只需说：对任意 $x_n \to x_0$，$f(x_n) \to L$（由已知），再由序列极限的根号性质（TBB 习题 2.4.16）得 $\sqrt{f(x_n)} \to \sqrt{L}$——两步完成。TBB 原文精准地概括了这种策略的精髓："函数极限理论可以归约为序列极限理论……我们可以调用既有的序列经验，去发现关于函数极限的新事实。"（"The theory of function limits can be reduced to the theory of sequence limits... we can call on our experience with sequences to discover new facts about function limits."）
>
> 这种"归约"（reduction）策略在计算机科学中无处不在。CLRS 算法导论中，你反复看到 NP-完全性证明的基本手法就是把一个新问题归约到已知的 NP-完全问题。这里完全类似：把函数极限的证明归约到序列极限的已知定理库中。掌握这种"通过等价定义切换工作语言"的元技能，比记住任何一个具体证明都更重要。

---

> <span style="color:#7f8c8d;">本页末尾为习题区（Exercises 5.1.13 起，书页 p.184），按约定保留英文原文、不收录。</span>
