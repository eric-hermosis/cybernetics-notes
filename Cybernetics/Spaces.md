### The Geometry of Latent Space

Consider two photographs of the same cat taken from different angles. The intensity of almost every pixel may change between exposures, yet both photographs depict the same animal. Conversely, a small change in a photograph may obscure the very feature we need to distinguish one animal from another. Which variations of an observation matter depends on what we wish to infer.

One proposed explanation for the success of deep learning is that high-dimensional observations often concentrate near a smooth space of much lower dimension. This idea is known as the **manifold hypothesis**. To give it a precise meaning, we shall distinguish the state of an experiment, the observation we make of that state, and the information we wish to recover from the observation.

## States and observations

Let $\Omega$ be the set of possible states of an experiment. We shall call $\Omega$ the **latent space** and denote a state by $\omega$. In our photographic experiment, a state specifies the animal, its posture, the position of the camera, the illumination, and whatever other conditions we choose to include in the model.

An **observation** is a map

$$
X:\Omega\longrightarrow\mathcal X\subseteq\mathbb R^D.
$$

For a digital photograph, $D$ is the number of recorded intensity values. If we repeat the experiment $N$ times, we obtain a dataset

$$
\mathcal D=(\mathbf x_1,\ldots,\mathbf x_N),
\qquad
\mathbf x_i=X(\omega_i).
$$

The distinction between $\omega$ and $\mathbf x$ has an immediate consequence. Two states may produce the same observation. If the camera shows only the head of an animal, the position of its tail may be impossible to recover from the image. Any inference based on the image alone must give the same answer for all states that produce it.

## Distance and neighborhoods

Suppose that we can compare states by means of a distance function

$$
d:\Omega\times\Omega\longrightarrow[0,\infty).
$$

For all $\omega,\omega',\omega''\in\Omega$, we require

$$
\begin{aligned}
d(\omega,\omega')&=0 \quad\Longleftrightarrow\quad \omega=\omega',\\
d(\omega,\omega')&=d(\omega',\omega),\\
d(\omega,\omega'')&\leq d(\omega,\omega')+d(\omega',\omega'').
\end{aligned}
$$

These conditions make $(\Omega,d)$ a **metric space**. A choice of metric expresses a judgment about which differences matter. In a comparison based on anatomy, we might expect a domestic cat to be closer to a tiger than to a cow. A comparison based on body mass alone could give a different ordering.

The open ball of radius $r>0$ centered at $\omega$ is

$$
B_r(\omega)=
\{\omega'\in\Omega\mid d(\omega,\omega')<r\}.
$$

A subset $U\subseteq\Omega$ is **open** if each of its points lies at the center of an open ball contained in $U$. The collection of all such sets is the topology induced by $d$,

$$
\mathcal T_d=
\left\{
U\subseteq\Omega\ \middle|\
\forall\,\omega\in U,\ \exists\,r>0
\text{ such that } B_r(\omega)\subseteq U
\right\}.
$$

Every open set is a union of open balls and may consist of several disconnected regions. Once we know $\mathcal T_d$, we can discuss continuity and local properties without referring to the numerical value of the distance. We do lose some information in passing to the topology. Two metrics can induce the same open sets and disagree about which of two states is closer to a third.

## Classes and classification

A classification task assigns a label to each state. Let $\mathcal Y$ be a finite set of labels and let

$$
Y:\Omega\longrightarrow\mathcal Y
$$

denote the quantity we wish to infer. For each label $\alpha$, define its **class** by

$$
\mathcal C_\alpha
=Y^{-1}(\{\alpha\})
=\{\omega\in\Omega\mid Y(\omega)=\alpha\}.
$$

The nonempty classes form a partition of $\Omega$. The same experiment admits many such partitions. We might classify animals by species, by family, or by whether their mass exceeds a prescribed value.

A classification by species determines a classification by family. More generally, we say that $Y_2$ **refines** $Y_1$ if there exists a map $\pi$ between their label sets such that

$$
Y_1=\pi\circ Y_2.
$$

Each class of the finer partition then lies inside a class of the coarser partition.

### Local stability

A small change in the position of the camera should leave the species of the animal unchanged. If the label remains unchanged under *every* sufficiently small perturbation of a state $\omega$, we say that the classification is **locally stable** at $\omega$. Equivalently,

$$
\exists\,r>0\quad
B_r(\omega)\subseteq\mathcal C_{Y(\omega)}.
$$

Thus the interior of a class consists precisely of its locally stable states. Requiring stability at every point would force every class to be open. Its complement, being a union of the other classes, would also be open. On a connected space this would allow only one nonempty class.

A simple experiment illustrates the role of the boundary. Let $m>0$ be the mass of an animal and let $\mathbf u\in S^1$ describe the direction from which we observe it. We consider the idealized state space

$$
\Omega=(0,\infty)\times S^1,
\qquad
S^1=\{\mathbf u\in\mathbb R^2\mid \|\mathbf u\|=1\},
$$

with its usual product topology. We wish to determine whether the mass reaches a threshold $m_0>0$. Our classification is

$$
Y(m,\mathbf u)=
\begin{cases}
0 & \text{if } m<m_0,\\
1 & \text{if } m\geq m_0.
\end{cases}
$$

At $m=m_0$, a change in viewing direction leaves the label unchanged, while an arbitrarily small decrease in mass changes it. The boundary $\{m_0\}\times S^1$ belongs to the second class. Neither class contains a neighborhood of any boundary point.

## Features and representations

We describe a state quantitatively by assigning numbers to its observable properties. A **feature** is a real-valued function $f:U\to\mathbb R$ defined on some region $U\subseteq\Omega$. A finite collection of features defines a **representation**

$$
\psi:U\longrightarrow\mathbb R^n,
\qquad
\psi(\omega)=\bigl(f^1(\omega),\ldots,f^n(\omega)\bigr).
$$

We call $\psi(U)$ the feature space of this representation. Mass, body length, and head width are possible features of an animal. Whether they determine its species is a question about the experiment and the population under study.

### When do features determine a class?

A representation $\psi$ is **sufficient for the task** $Y$ on $U$ if there exists a function $h:\psi(U)\to\mathcal Y$ such that

$$
Y(\omega)=h(\psi(\omega))
\qquad\text{for every }\omega\in U.
$$

Here we mean exact recovery of a deterministic label. This condition has a useful equivalent formulation.

**Proposition.** A representation is sufficient for $Y$ on $U$ if and only if, for every pair $\omega,\omega'\in U$,

$$
\psi(\omega)=\psi(\omega')
\quad\Longrightarrow\quad
Y(\omega)=Y(\omega').
$$

**Proof.** If $Y=h\circ\psi$ on $U$, applying $h$ to equal feature values gives equal labels. Conversely, for each $\mathbf z\in\psi(U)$, choose any state $\omega$ such that $\psi(\omega)=\mathbf z$ and set $h(\mathbf z)=Y(\omega)$. The implication guarantees that the choice of state has no effect on the answer. $\square$

In the threshold experiment, the single feature $\psi(m,\mathbf u)=m$ suffices to determine the label. It tells us nothing about the viewing direction.

There is a further restriction when the machine has access only to $X(\omega)$. Every representation it computes has the form $\psi=F\circ X$. If two states with different labels produce the same observation, the proposition rules out exact classification by *any* such representation. Even a feature as useful as mass may be inaccessible to a machine given only a photograph.

## Local coordinates and the manifold hypothesis

We now ask how many features we need to describe a state completely, at least within a neighborhood. In the threshold experiment, mass and a viewing angle appear to be enough. Yet a single continuous choice of angle fails somewhere on the circle. As the camera crosses the direction we have chosen as the origin, its angle jumps from nearly $2\pi$ to zero.

We can avoid this discontinuity by using several local descriptions. On the circle with the direction $(1,0)$ removed, choose an angle in $(0,2\pi)$. On the circle with $(-1,0)$ removed, choose an angle in $(-\pi,\pi)$. Together, the two descriptions cover every possible direction. Where both apply, their angles either agree or differ by $2\pi$.

This example motivates two assumptions about the features available to describe a state. We assume throughout that $(\Omega,d)$ is separable, so its topology has a countable base. As a metric space, it is also Hausdorff.

**Local coordinates.** There exists a fixed integer $k$ such that every state belongs to an open set $U_\alpha$ on which $k$ continuous features define a homeomorphism

$$
\psi_\alpha:U_\alpha\longrightarrow V_\alpha,
\qquad V_\alpha\subseteq\mathbb R^k\ \text{open}.
$$

The feature values uniquely determine the state within $U_\alpha$, and the inverse map depends continuously on those values. The pair $(U_\alpha,\psi_\alpha)$ is a **coordinate chart**.

**Smooth compatibility.** Whenever $U_\alpha\cap U_\beta\neq\varnothing$, the change of coordinates

$$
\psi_\beta\circ\psi_\alpha^{-1}:
\psi_\alpha(U_\alpha\cap U_\beta)
\longrightarrow
\psi_\beta(U_\alpha\cap U_\beta)
$$

is smooth in both directions.

These charts form a smooth atlas and give $\Omega$ the structure of a **smooth manifold** of dimension $k$. The existence of such features is an additional hypothesis about the experiment. The metric alone does not guarantee it.

In our example, the charts have coordinates $(m,\theta)$ and their transition maps are smooth on each component of the overlap. Both charts cross the classification boundary $m=m_0$. A chart answers the question of how to describe a state locally. A class answers the question of which states have the same label.

### Intrinsic and ambient dimension

Suppose that $X:\Omega\to\mathbb R^D$ is a smooth embedding. Its image

$$
\mathcal M=X(\Omega)\subseteq\mathbb R^D
$$

is then a smooth submanifold of dimension $k$. When $k\ll D$, a small number of local coordinates determines a large number of recorded values. This is an exact form of the manifold hypothesis.

An observation map may also identify distinct states or lose rank. In that case its image need not be a smooth manifold of dimension $k$. We shall return to the case of noisy observations once we have introduced a probability measure.

## Tangent space

On a general manifold there is no intrinsic way to subtract two states or to multiply a state by a scalar. We can nevertheless describe the direction in which a state changes by recording how its features change.

Let $\gamma:(-\epsilon,\epsilon)\to\Omega$ be a smooth curve with $\gamma(0)=\omega$. For each smooth real-valued function $f$ defined near $\omega$, its rate of change along the curve is

$$
v(f)=\left.\frac{d}{dt}f(\gamma(t))\right|_{t=0}.
$$

This operation is linear and obeys the product rule. We use these properties to define a tangent vector without choosing a particular curve.

**Definition.** A **tangent vector** at $\omega$ is a derivation $v$ on the germs of smooth real-valued functions at $\omega$. Two functions define the same germ if they agree on some neighborhood of $\omega$. For all such functions $f,g$ and all $a,b\in\mathbb R$, a derivation satisfies

$$
\begin{aligned}
v(af+bg)&=a\,v(f)+b\,v(g),\\
v(fg)&=f(\omega)v(g)+g(\omega)v(f).
\end{aligned}
$$

The set of all derivations at $\omega$ forms a real vector space, the **tangent space** $T_\omega\Omega$. The product rule applied to $1\cdot1$ gives $v(1)=0$, so linearity implies that $v$ vanishes on constants.

### Coordinate expression

Choose a chart $\psi=(x^1,\ldots,x^k)$ around $\omega$. Write $\mathbf a=\psi(\omega)$ and $F=f\circ\psi^{-1}$. On a sufficiently small ball around $\mathbf a$, the fundamental theorem of calculus along a straight segment gives the exact identity

$$
F(\mathbf x)-F(\mathbf a)
=\sum_{\mu=1}^k(x^\mu-a^\mu)G_\mu(\mathbf x),
$$

where

$$
G_\mu(\mathbf x)=
\int_0^1
\frac{\partial F}{\partial x^\mu}
\bigl(\mathbf a+t(\mathbf x-\mathbf a)\bigr)\,dt.
$$

Each $G_\mu$ is smooth and $G_\mu(\mathbf a)=\partial F/\partial x^\mu(\mathbf a)$. Composing the identity with $\psi$ and applying $v$, the terms containing $v(G_\mu\circ\psi)$ vanish because $x^\mu(\omega)-a^\mu=0$. Hence

$$
v(f)=
\sum_{\mu=1}^k
v(x^\mu)
\frac{\partial(f\circ\psi^{-1})}{\partial x^\mu}(\mathbf a).
$$

We define the coordinate derivations by

$$
\left.\frac{\partial}{\partial x^\mu}\right|_\omega(f)
=
\frac{\partial(f\circ\psi^{-1})}{\partial x^\mu}(\mathbf a).
$$

They span $T_\omega\Omega$ by the preceding identity. Applying them to the coordinate functions $x^\nu$ gives the Kronecker delta $\delta^\nu_\mu$, which proves linear independence. Thus every tangent vector has a unique expansion

$$
v=\sum_{\mu=1}^k v^\mu
\left.\frac{\partial}{\partial x^\mu}\right|_\omega,
\qquad
v^\mu=v(x^\mu).
$$

In a second coordinate system $(y^1,\ldots,y^k)$, the same vector has components

$$
\widetilde v^\nu
=v(y^\nu)
=\sum_{\mu=1}^k
\frac{\partial y^\nu}{\partial x^\mu}(\omega)\,v^\mu.
$$

The components change with the chart, while the number $v(f)$ is independent of the coordinates used to compute it. Every such derivation can be realized by a curve. In the chosen coordinates, take the straight line $\mathbf a+t(v^1,\ldots,v^k)$ for sufficiently small $t$ and map it back to $\Omega$ through $\psi^{-1}$.

The disjoint union of the tangent spaces is the **tangent bundle**

$$
T\Omega=\bigsqcup_{\omega\in\Omega}T_\omega\Omega.
$$

The coordinate transformation above gives it a smooth structure of dimension $2k$, with local coordinates $(x^1,\ldots,x^k,v^1,\ldots,v^k)$.

## Cotangent space

A tangent vector describes a possible infinitesimal change of state. We now ask how a given feature responds to that change.

The **cotangent space** at $\omega$ is the dual vector space

$$
T_\omega^*\Omega
=\operatorname{Hom}_{\mathbb R}(T_\omega\Omega,\mathbb R).
$$

Its elements are called **covectors**. Every smooth feature $f$ determines a covector, its **differential** at $\omega$, through the rule

$$
df_\omega(v)=v(f).
$$

In particular, the differentials of the coordinate functions form the dual basis, since

$$
dx^\mu_\omega
\left(\left.\frac{\partial}{\partial x^\nu}\right|_\omega\right)
=\delta^\mu_\nu.
$$

A covector $p\in T_\omega^*\Omega$ therefore has the coordinate expression

$$
p=\sum_{\mu=1}^k p_\mu\,dx^\mu_\omega,
\qquad
p(v)=\sum_{\mu=1}^k p_\mu v^\mu.
$$

For the differential of a feature we obtain

$$
df_\omega=
\sum_{\mu=1}^k
\frac{\partial(f\circ\psi^{-1})}{\partial x^\mu}
\bigl(\psi(\omega)\bigr)\,dx^\mu_\omega.
$$

The **cotangent bundle**

$$
T^*\Omega=\bigsqcup_{\omega\in\Omega}T_\omega^*\Omega
$$

is a smooth manifold of dimension $2k$ with local coordinates $(x^1,\ldots,x^k,p_1,\ldots,p_k)$. A smooth assignment of a covector to each point is a **differential one-form**. For example, a smooth function $f$ on $\Omega$ defines the one-form $df$.

### Which changes can a representation detect?

For a smooth representation $\psi=(f^1,\ldots,f^n)$, the differential collects the responses of all its features,

$$
d\psi_\omega(v)
=\bigl(df^1_\omega(v),\ldots,df^n_\omega(v)\bigr)
\in\mathbb R^n.
$$

The kernel of this linear map consists of the directions that leave every feature unchanged to first order. In the mass and viewing angle experiment, write

$$
v=\dot m\left.\frac{\partial}{\partial m}\right|_\omega
+\dot\theta\left.\frac{\partial}{\partial\theta}\right|_\omega.
$$

For the representation $\psi(m,\mathbf u)=m$, we have

$$
d\psi_\omega(v)=\dot m,
\qquad
\ker d\psi_\omega=
\operatorname{span}\left\{
\left.\frac{\partial}{\partial\theta}\right|_\omega
\right\}.
$$

The representation discards the viewing direction entirely and still determines the threshold label. In general, vanishing to first order is a weaker property. For instance, the feature $\cos\theta$ has zero angular derivative at $\theta=0$, although every sufficiently small nonzero rotation away from zero changes its value.

## Probability space

The geometry of $\Omega$ specifies which states are close and how features vary. To describe how frequently different states occur, we equip $\Omega$ with a probability measure.

The **Borel $\sigma$-algebra** is the smallest $\sigma$-algebra containing every open set,

$$
\mathcal B(\Omega)=\sigma(\mathcal T_d).
$$

A probability measure $P$ on this $\sigma$-algebra gives us the probability space

$$
(\Omega,\mathcal B(\Omega),P).
$$

Let $(\mathcal E,\mathcal F)$ be a measurable space. A **random variable** with values in $\mathcal E$ is a map $Z:\Omega\to\mathcal E$ such that

$$
Z^{-1}(A)\in\mathcal B(\Omega)
\qquad\text{for every }A\in\mathcal F.
$$

In particular, every continuous real-valued feature is measurable with respect to the Borel $\sigma$-algebra on $\mathbb R$. For a finite label set equipped with all its subsets, the classification $Y$ is measurable precisely when each class is Borel. In that case,

$$
P(Y=\alpha)=P(\mathcal C_\alpha).
$$

A measurable representation $\psi:\Omega\to\mathbb R^n$ induces a probability measure on feature space. This measure, called the **pushforward** of $P$ by $\psi$, is given by

$$
P_\psi(A)=(\psi_*P)(A)=P\bigl(\psi^{-1}(A)\bigr)
\qquad
\text{for } A\in\mathcal B(\mathbb R^n).
$$

### Stability with probability one

We can now express the hypothesis that almost every state admits a neighborhood on which the classification is constant,

$$
P\left(
\bigcup_{\alpha\in\mathcal Y}
\operatorname{int}(\mathcal C_\alpha)
\right)=1.
$$

In the threshold experiment this condition reduces to $P(m=m_0)=0$. It holds whenever the mass has a continuous probability density. A distribution that assigns positive probability to the threshold itself would violate it, even though the geometry and the classification rule remain the same.

### Observations near a manifold

Finally, let $P_X$ denote the distribution of the recorded observations, including any measurement noise. For a candidate smooth submanifold $\mathcal M\subseteq\mathbb R^D$ of dimension $k\ll D$, define

$$
\operatorname{dist}(\mathbf x,\mathcal M)
=\inf_{\mathbf z\in\mathcal M}\|\mathbf x-\mathbf z\|_2.
$$

A probabilistic version of the manifold hypothesis asks whether there exists such a manifold for which

$$
\int_{\mathbb R^D}
\operatorname{dist}(\mathbf x,\mathcal M)^2\,dP_X(\mathbf x)
\leq\varepsilon^2.
$$

Here $\varepsilon$ sets the tolerated root mean square distance from the manifold. To make this a meaningful empirical question, we must also restrict the geometric complexity of the candidate manifolds. A sufficiently winding curve can pass through any finite collection of distinct points in the plane. Its agreement with the sample alone tells us little about future observations.

The dimension needed to describe observations and the number of features needed to solve a task answer different questions. Our idealized experiment requires two local coordinates to specify a state. One feature determines whether the animal reaches the prescribed mass. Whether a photograph supplies that feature is a third question, settled by the observation map.
 