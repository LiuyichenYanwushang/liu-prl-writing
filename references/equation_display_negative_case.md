# 反面案例：行间公式过度展示（Eq. (5)）

## 一、发生了什么

在把 Fig. 2 的响应介绍从 “Twisted odd-parity models” 移到 “Twist- and gate-tuned response.” 时，我保留了原来的两行 `align`，把第二阶自旋流张量的定义与分量关系（当时的 Eq. (5)）继续作为行间公式：

```latex
\begin{equation}
 \begin{aligned}
 \delta j_\alpha^{s_z}&=e^2\tau^2\sum_{\beta\gamma}\mathcal C_{\alpha;\beta\gamma}E_\beta E_\gamma,\\
 \mathcal C_{y;xx}&=-\mathcal C_{y;yy}=\mathcal C_{x;xy}=\mathcal C_{x;yx}\equiv\mathcal C_\perp^{(2)}.
 \end{aligned}
\label{eq:spincurrent}
\end{equation}
```

用户逐条检查后指出：

- Eq. (4) 的长 χ 积分可以保留为单栏行间公式；
- Eq. (5) 这种张量定义和分量关系应当和此前一样是**行内**的，不应单独占用一个行间编号。

已改为同一段中的 inline 数学并删除 `eq:spincurrent` 标签。

## 二、为什么这是错误

1. **它只是定义/分量关系，不是本文必须独立展示的核心方程。** 行间公式应服务于推导的视觉停顿和编号引用；一个短定义、张量关系或两行代数恒等式，读者完全能在句内跟上。
2. **迁移段落时只做了“搬家”，没有重新审公式。** 原位置是行间，不等于新位置仍应是行间；规则 9 要求每次落笔前重新问“这个公式是否极重要、是否必须编号”。
3. **两行 `align` 制造了虚假的重要性。** 它占用了额外的竖向空间，还把本可 inline 的公式变成正文结构的一部分；PRL 版面珍贵，不能靠 display 数量撑重量。
4. **没有在搬迁后做最终公式审计。** 完成中文/英文段落调整后，应逐条查看全部行间公式，而不是只检查语法和编译。

## 三、自省

这是对既有铁律 9 的重复违反，不是新情况；根因是“照搬旧排版”而不是“重新做公式门槛判断”。以后任何**段落迁移、缩短、扩写、换节**之后，必须把涉及的行间公式重新过一遍：

- 是否真的极重要？
- 是否必须编号、是否会被正文引用？
- 是否一条 inline 就能写清？
- 这是定义/恒等式/分量关系，还是核心响应方程？

只要“能 inline”且不是必须编号的核心结果，就 inline，不使用 `align`，不保留无用 label。

## 四、正确的判断

- **Eq. (4)**：响应系数 χ 的完整定义，含积分、求和、费米面权重；保留行间，并编号。
- **Eq. (5)**：第二阶自旋流的分量定义与对称关系，改成 inline：
  `... the second-order response tensor \(\mathcal C_{\alpha;\beta\gamma}\) in \(\delta j_\alpha^{s_z}=e^2\tau^2\sum_{\beta\gamma}\mathcal C_{\alpha;\beta\gamma}E_\beta E_\gamma\), with \(\mathcal C_{y;xx}=-\mathcal C_{y;yy}=\mathcal C_{x;xy}=\mathcal C_{x;yx}\equiv\mathcal C_\perp^{(2)}\), has only ...`

以后每篇稿件的行间公式都要做同等级检查，防止再犯。
