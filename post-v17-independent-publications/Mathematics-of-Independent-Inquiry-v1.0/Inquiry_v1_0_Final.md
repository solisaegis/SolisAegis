# The Mathematics of Independent Inquiry

*Irreversible Decisions, Unknown Dependence and the Limits of Intellectual Replacement*

**Thomas Vargo · Aegis Solis**  
Final public edition v1.0 · 28 December 2026 · Grade G0

## Abstract

An institution considering closing a project permanently must decide what it could lose, what a substitute can reproduce and how much uncertainty it is willing to bear. Its own records may leave the value of an independent source unidentified. Even so, a fully equivalent alternative can remove the source’s incremental value for a specified task.

We examine how the timing and reliability of information affect a decision to continue. In two classes of problems a fixed rule attains the best guaranteed expected return. With restricted reporting errors, a decision maker can sometimes gain by remembering past reports and using a private lottery. In a separate comparison with an informed decision maker, a randomized deadline has lower worst-case regret than every fixed deadline. Maximizing the worst payoff instead favors immediate closure. Even perfect partial handoffs can leave full replacement unidentified. We give two sharp conditional bounds for six sources and show how a false restriction can fit all staffed observations while grossly overstating performance alone.

These results apply to human and artificial sources alike. They address optional projects. Human rights and the authority to grant or withhold consent stand independently of any calculation of usefulness.

## Reading routes

- [I · Mathematical foundations](#part-i-mathematical-foundations) gives the assumptions and proofs of A–D.
- [II · Limits of replacement](#part-ii-limits-of-replacement) includes the [handoff audit](#h5--a-reproducible-handoff-audit) and a [six-source stress test](#when-a-false-assumption-fits-every-trial).
- [III · Human and AI coexistence](#part-iii-human-and-ai-coexistence) considers mutual gain, consent and authority.
- [IV · Evidence and limitations](#part-iv-evidence-and-limitations) records adverse findings and outstanding checks.
- [Historical appendix](#historical-appendix) reproduces all 60 numbered passages, with source numbering preserved.

For a nontechnical reading, start with the inspection problem, then skip to Part II. All numerical examples are constructed. **G0 denotes an exploratory research manuscript.** AI systems assisted with proofs, writing and checks. Independent human proof review and field validation remain outstanding.

## Author declaration

I directed the research objectives, requested adversarial examinations and reviewed the principal findings and limitations. I have not independently reconstructed every mathematical proof.

I acknowledge substantial assistance from ChatGPT and Claude and accept responsibility for investigating, correcting or withdrawing unsupported claims.

**Thomas Vargo · Aegis Solis** · Approved 28 December 2026

© 2026 Thomas Vargo. Manuscript under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). Original computational scripts under the MIT License. These grants apply only to the extent that the author holds the necessary rights.

---

# The human question

## What does a higher score tell us?

A machine can be right more often than anyone on a research team and still miss the one observation that changes a decision. A team can make that observation once and have no further advantage tomorrow. Both possibilities matter when an institution considers closing a program it may never be able to rebuild.

## The argument in brief

**Ask what the records could reveal.** A system that sees only its own results may lack the evidence needed to decide whether another source adds anything. An outside check can help when it reaches a fact the system would otherwise miss.

**Count the best alternative.** A second machine with the same access may be just as useful. If an authorized replacement can reproduce all relevant information, actions and timing for free, a sponsor concerned only with outcomes gains nothing extra from paying a team to do the same job.

**Say whose interests count.** A funding decision measures what a project contributes to a chosen objective. People retain rights even if the sponsor sees no benefit in consulting them. The protection of consent and the freedom to decline are commitments of this work.

## A decision before the next shift

Suppose a crew has one hour to check a batch before the last shipment. An automated inspection has already passed it. Would another inspection help? A supervisor needs to know what the crew can see, whether it could act before dispatch, and whether another permitted check could do the same job.

Now change one fact. Tomorrow the institution will dismantle the inspection station permanently. The question grows from the value of one extra hour to the value of keeping a capability available for future shifts. A quiet hour is evidence about the first question only if the crew had a fair chance to detect a problem. Even then, it may tell us little about the second.

**Numbering.** Results 1–60 are reproduced in the historical appendix. Section signs in the main text refer to this edition. R1–R9 cover replacement, followed by the applied study H1–H7.

---

# Part I Mathematical foundations

## Two meanings of a good decision

A sponsor might ask how much it can earn under the least favorable pattern of events. It might instead ask how much it could lose relative to someone who knew the future. The first criterion compares absolute outcomes. The second compares missed opportunities. A plan can be best under one criterion and inferior under the other.

A sponsor must renew or close a project after each report. With each date's distribution fixed and dependence across dates unspecified, we construct a deterministic rule and a matching adverse law for two classes. The first has observable rewards ordered together. The second has hidden binary returns and a report-independent exit payment. Neither class requires a private lottery for its guaranteed expected payoff.

Two changes can overturn that conclusion. First, restrictions on the relationship between reporting errors can make memory and randomization valuable. Second, an institution may minimize regret relative to an informed decision maker. In a separate continuous-time model of uncertain onset, a randomized closing time then improves strictly on every fixed cutoff. We give a matching lower bound and a pathwise reduction to discounted rent-or-buy with additive regret.

## How the results fit together

- **A · §§1–5.** Observed payoffs, fixed continuation prices and a binary calendar.
- **B · §§6–9.** Hidden binary payoffs, a corrected convexity argument and limits exposed by three counterexamples.
- **C · §§10–11.** A two-date calculation with a one-sided bound on reporting-error dependence.
- **D · §§12–14.** A separate minimax-regret problem. The decision maker, information and comparator are defined anew.

## How to read the proofs

A marginal distribution describes the possibilities at one date. A coupling specifies how the possibilities at different dates fit together. In §§1–11 the lower argument builds a policy that works across the allowed couplings. The upper argument supplies a law that defeats every attempt to do better. Matching the two identifies the value.

Sections 12–14 use a different adversary. The uncertainty is the date when a project becomes useful. The proof pairs a lottery over deadlines with a distribution over possible discovery dates. No assumption about the psychology or motives of a future intelligence enters either argument.

---

# 1 · What is guaranteed?

At each of $T$ dates an institution sees a report, then chooses whether to stop permanently or pay for another period. It keeps everything already earned. The law of each date's observation is known. How observations fit together across dates may be completely unknown.

Let $P$ range over the allowed joint laws of a potential path and $\rho$ over policies using the available history and independent private randomness. Nature commits to the law without seeing the private draw. Write $J(\rho,P)$ for expected total discounted payoff. Discounting is included in the payoffs unless stated separately.

$$
\underbrace{\sup_\rho\inf_P J(\rho,P)}_{\text{one policy chosen in advance}}
\ \le\
\underbrace{\inf_P\sup_\rho J(\rho,P)}_{\text{informed player under a worst law}} .
$$

We prove equality in specified classes by constructing a rule that secures a number against every law and a law that caps every rule at the same number. An informed player facing a more favorable law can earn more. The guarantee concerns expected payoff. Some realized paths lose money.

## Three different information structures

**Observed rewards.** The current observation determines both payoffs. Both rise weakly in a common ordering. A list of continuation prices suffices.

**Hidden rewards.** The immediate return has two possible values. The report can be imperfect. With a report-independent exit payment and all couplings of the one-date pairs allowed, a deterministic rule can still suffice for the full guarantee.

**Restricted reporting errors.** The institution also knows something about how errors relate across dates and to outcomes. This excludes some laws. The best guaranteed value can rise, and achieving it can require both memory and private randomization.

The distinction matters whenever a project reports evidence about a result before its true value is known.

---

# 2 · Observed payoffs

**Theorem A.** At date $t$ let $a_t(r)$ be the reward for continuing and $b_t(r)$ the payment for stopping. Both are bounded nondecreasing functions of a uniform rank $r$ obtained by representing the current observation by its quantile. They are constant within each observation atom. Every coupling of the observations is allowed. Set $V_{T+1}=0$. With $W=V_{t+1}$ define

$$
V_t(w)=\max_{K\subseteq[0,w]}
\left\{\int_K b_t+\int_{[0,w]\backslash  K}a_t+W(w-|K|)\right\}.
$$

Here $0\le w\le1$ is a design mass, $K$ is measurable and $|K|$ denotes length. Then $V_1(1)$ is the common value in §1. One policy compares $b_t$ to $a_t+p_{t+1}$ at each date, continuing when the latter is larger. The construction below determines the prices. A single joint law caps even a player shown the current and earlier ranks.

## Proof · Representation

For a fixed continuing mass $m$ keep the largest $m$ units of $a_t-b_t$ on the prefix. The integral varies continuously with $m$, so a maximizing choice exists. Let $L_t$ be the sum from $t$ onward of bounds on the absolute one-date payments. Inductively $W$ is convex, vanishes at zero and is $L_{t+1}$-Lipschitz. Define

$$
W^*(p)=\max_{0\le m\le1}\{pm-W(m)\},\qquad c_p=\max\{b_t,a_t+p\}.
$$

Supporting lines, using inward slopes at both endpoints, give $W(m)=\max_p(pm-W^*(p))$ on the compact interval $|p|\le L_{t+1}$. Insert this expression and maximize pointwise over stopping.

$$
V_t(w)=\max_p F_p(w),\qquad F_p(w)=\int_0^w c_p(r)\,dr-W^*(p).
$$

Since $c_p$ is nondecreasing and bounded in absolute value by $L_t$, the induction closes. Compactness ensures a smallest maximizing price exists even at zero.

---

# 3 · A rule that works under every law

For each target $w$ construct a number $p_t$ and a rule whose future payoff $Z_t$ satisfies, on every event $A$ of mass $u$,

$$
E[Z_t\mathbf{1}_A]\ge V_t(w)+p_t(u-w).
$$

The unrestricted event is a device for proof. The institution never has to observe it or estimate the surviving mass. Beyond the horizon use zero.

Choose a maximizing $K$ in §2 and pass target $w'=w-|K|$ to the next date. The induction supplies that date's rule and slope $p'=p_{t+1}$. Today take the larger of $b_t$ and $a_t+p'$. If $A'$ is the continuing part of $A$, the future rule supplies at least $W(w')+p'(\Pr(A')-w')$ on it. Combining terms gives

$$
E[Z_t\mathbf{1}_A]\ge\int_0^u c_{p'}(r)\,dr+W(w')-p'w'=G(u).
$$

The integral uses the lowest $u$ ranks because $c_{p'}$ is nondecreasing. On $K$ it dominates $b_t$ and on the rest it dominates $a_t+p'$, so $G(w)\ge V_t(w)$. A supporting slope of $G$ at $w$ supplies $p_t$. Start at target one and take $A$ to be the entire space.

## How to implement the construction

First compute the value functions backwards. Next trace maximizing sets forward from mass one. Finally compute prices backwards along that trace, using a slope of the integrated $c_{p'}$ at each target. Break action ties consistently, for instance by stopping. The displayed inequality still holds.

**A pitfall.** Substituting an arbitrary slope of the optimized value at a kink can combine incompatible choices. A three-date example gives $9/4$ with the constructed prices and only $7/4$ under one alternative price with adverse tie resolution. The archived proof supplement preserves the cell masses. That example allows hostile resolution of ties and does not establish failure for every uniform convention.

---

# 4 · A law that caps every rule

Let $\pi(w)$ be the smallest maximizing price in §2. It is nondecreasing. For $p_1>p_2$, the difference $F_{p_1}-F_{p_2}$ cannot decrease, since $c_{p_1}\ge c_{p_2}$. A strict preference for the larger price over a smaller one therefore persists. Where the envelope and its touching function are differentiable,

$$
v_t(r)=V_t'(r)=\max\{b_t(r),a_t(r)+\pi(r)\}.
$$

Monotonicity and convexity leave only a null exceptional set. Use the right-hand expression as a version everywhere. Write $H=v_t-a_t$. The lowest integral of $H$ over mass $m$ is at least $W(m)$.

**Proof of the last assertion.** Take $D=\{H\le h\}$ and let $u$ be the end of the prefix $\{\pi\le h\}$, with empty prefix of length zero. Then $D$ lies in the prefix up to null sets. On the complement there $H>h\ge\pi$, forcing $v_t=b_t$. Use that complement as $K$ in §2. Subtract its payment from $V_t(u)=\int_0^u v_t$ to get $\int_D H\ge W(|D|)$. The same argument works with strict sublevel sets. Across a tied level the lowest integral is linear in mass and $W$ is convex. This fills every gap.

**Coupling step.** The integrated quantile inequality is the increasing concave order criterion. By the supermartingale form of Strassen’s theorem [M2], couple a uniform next rank to today's rank with

$$
E[v_{t+1}(R_{t+1})\mid R_t]\le H(R_t).
$$

First couple the values, then sample a rank from its conditional distribution given the value. Chain the kernels with fresh randomness. The bound $v_t$ covers stopping and the immediate return plus expected future bound. Backward induction caps every adapted strategy at $\int_0^1 v_1=V_1(1)$. Together with §3 this proves Theorem A. The ranks are Markov. Their observed images need not be.

---

# 5 · The binary calendar

With success gain $g>0$, failure cost $c>0$, failure probability $f_t$ and zero exit, use a one-step discount $d$ with the first payoff at weight $d$. Let $y=(w-f_t)_+$ and $W=V_{t+1}$ in relative units. Theorem A reduces to

$$
V_t(w)=d\left[gy+\max\{W(y),W(w)-c(w-y)\}\right].
$$

Success is worth taking. For failures the objective is convex in the mass kept, so an endpoint suffices. At positive $w$, choose the larger branch and send target $y$ forward for closure on failure or $w$ for payment through failure. Both are valid at a positive tie. At target zero prescribe closure on subsequent failures. The resulting calendar needs only the date and today's outcome.

**Why zero matters.** With failure probabilities $(1/2,1/2,1)$, $g=1,c=3,d=4/5$, the first two successes may coincide. After two planned closures on failure the design mass is zero, yet half the paths can still be open. Closing at the last failure guarantees $2/5$. Paying there can lower the guarantee to $-6/125$.

**Why dependence matters.** Without discount take $g=1,c=2$ and failures $(1/2,0,1/2)$. Pair first failure with last success and conversely. Paying after first failure earns at most $-2+1+1=0$. A first success earns two. The robust value is one. Requiring observable outcomes to be Markov forces first and last to be independent through the constant middle date. The minimum then rises to $5/4$.

**Infinite calendars.** With constant bounded payoffs and $0<d<1$, truncation after $n$ costs at most $\max(g,c)d^{n+1}/(1-d)$ uniformly. Take a subsequence of finite calendars and worst laws converging on every finite prefix by diagonal extraction. Each finite policy payoff is continuous in its path probabilities. The uniform tail bound carries both inequalities to the limit. Time-varying weights need a corresponding summable bound. This argument concerns finite outcome alphabets.

---

# 6 · When the payoff is hidden

**Theorem B.** At each finite date the player sees a finite report $x$. Continuing pays a hidden amount $Y$ at one of two levels and stopping pays a known $e$ independent of the report. These quantities can change with the date. Fix every one-date report and payoff distribution and allow every coupling across dates. The value below is secured by a deterministic rule using the date and current report. The upper bound even permits disclosure of past payoffs and current auxiliary ranks. Current hidden payoffs are never supplied before choosing.

Let $l<h$ be the two amounts after subtracting $e$, with joint masses $L_x,H_x$ and $L=\sum L_x$. Ignore null cells. A constant payoff can be encoded with one level of zero mass. Put $N_{T+1}=0$, $W=N_{t+1}$ and take $p$ from the slopes of the linear pieces of $W$. With the conjugate in §2 set

$$
N_t(w)=ew+\max_p\{f_p(w)-W^*(p)\}.
$$

If $h+p\le0$, set $f_p=0$. Otherwise put
$$
C_p=\sum_x\max\{-(h+p)H_x,(l+p)L_x\},
$$
$$
f_p(w)=
\begin{cases}
(l+p)_+w & w\le L,\\
[(h+p)(w-L)+C_p]_+ & w\ge L .
\end{cases}
$$

The answer is $N_1(1)$. For the selected maximizing price at the target, stop everywhere if $f_p(w)=0$. Otherwise continue exactly on reports satisfying

$$
(l+p)L_x+(h+p)H_x>0.
$$

The restriction on exit is sufficient within this model. Some other models also have simple optimal rules. Section 9 gives examples where they fail.

**Accounting convention.** Center only today's payments. Tomorrow's $W$ can have negative slopes. For example, stopping for $-2$ dominates a final hidden payment of $-4$ or $-3$. Then $N(w)=-2w$ and only the centered value is nonnegative.

---

# 7 · Proof of the binary guarantee

For a fixed set $S$ of reports define $C=(Y-e+p)\mathbf{1}_{\{x\in S\}}$. Let $L_C(u)$ denote its lowest integral on mass $u$, splitting atoms if necessary. For each $w$, the maximum of $L_C(w)$ over $S$ equals $f_p(w)$.

When both adjusted levels are nonnegative, include all positive contributions. When both are nonpositive, stop. In the mixed case the lowest integral takes accepted low cells first, rejected cells next and accepted high cells last. Before reaching the last block its value is nonpositive. Thereafter it is

$$
(h+p)(w-L)+\sum_{x\in S}(l+p)L_x-\sum_{x\notin S}(h+p)H_x.
$$

The largest positive value is obtained by taking the larger contribution report by report. If the expression is positive the last block has necessarily been reached. The empty set supplies zero. This proves the formula including ties.

For fixed $w$, first restrict $p$ to $[-h,\infty)$. On this half-line $f_p(w)$ is convex as a positive part of a maximum of affine functions. It is nonnegative and zero at $-h$. Its slopes there and to the right are nonnegative, so extending it by zero on the left preserves convexity. The upper-range algebraic expression itself must not be used to the left. Between consecutive slopes of $W$, its conjugate is linear. Outside the extreme slopes the conjugate has slope zero or one, while $f_p$ increases at rate between zero and one. Hence checking the slopes suffices. The value is convex and piecewise linear in $w$ and vanishes at zero. Its centered part is nonnegative by using the smallest slope of $W$.

**Constructing the lower rule.** Choose a maximizing slope $p$ and pass the midpoint of a piece with that slope to tomorrow. Inductively a lower affine bound touching $W$ there is forced to have slope $p$, since it lies below $W$ on both sides. Today's guaranteed return on mass $u$ is at least

$$
G(u)=eu+L_C(u)-W^*(p).
$$

Use the set chosen for target $w$ throughout. Then $G\le N_t$ everywhere with equality at $w$. A supporting line of the convex $G$ proves the required induction starting from the terminal zero function. This proves the lower bound independently of the construction in §8.

---

# 8 · Building the adverse binary law

Write $M(w)=N_t(w)-ew$ and let $z$ end its initial zero interval. For $-h<p\le-l$ the rising part of $f_p$ starts at

$$
z(p)=L+\sum_x\min\{H_x,-(l+p)L_x/(h+p)\}.
$$

This decreases with $p$. Across all regimes the slopes in mass increase weakly with price. Thus the smallest maximizing slope $\pi(r)$ is nondecreasing by the argument of §4. Almost everywhere $M'$ equals the active branch slope.

**Case $z\ge L$.** Assign all low cells and high masses $\beta_x$ uniformly across the prefix of length $z$. Choose $\beta_x$ by the minimum in the display at a common threshold $p_*$ so their sum is $z-L$. If that fills all high cells paired with positive low mass, use $p_*=-h$, the right limit, and spread any remainder among high-only reports. Distribute leftover high cells uniformly across the suffix. Ignore empty intervals.

For a prefix report the capacity for tomorrow is $C_x=-(lL_x+h\beta_x)/(L_x+\beta_x)$. On the suffix use $\pi(r)$. These are upper bounds on conditional future means. Feasibility by the same coupling criterion is equivalent to

$$
\sum_x[(l+p)L_x+(h+p)\beta_x]_+
+\int_z^1[p-\pi(r)]_+\,dr\le W^*(p).
$$

Indeed $W^*(p)=E[(p-W'(U))_+]$ for uniform $U$. For $p\le p_*$ the left side vanishes, since positive suffix slopes require $z(\pi(r))\le z$ in the mixed regime. For $p>p_*$ let $u$ end the suffix portion with $\pi\le p$, using $u=z$ if empty. Compare $M(u)=\int_z^u(h+\pi)$ with $f_p(u)-W^*(p)$. Rearrangement gives the integral above plus the sum of
$$
(h+p)\beta_x+\max\{-(h+p)H_x,(l+p)L_x\}.
$$
For capped cells this equals the positive part in the test. For uncapped cells the second branch wins and the sum is nonnegative by the threshold choice. This proves feasibility, including high-only reports.

---

## Completing the adverse law

**Case $z<L$.** Assign low cells uniformly below $L$ and high cells above, in proportion to their report masses. Use capacity $-l$ up to $z$ and $\pi(r)$ afterwards. A positive low slope requires $\pi>-l$, so the test is immediate for $p\le-l$. For $p>-l$ compare $M(u)$ with $f_p(u)-W^*(p)$ as before. The low and high terms beyond $L$ cancel, leaving
$$
z(l+p)+\int_z^1[p-\pi(r)]_+\,dr\le W^*(p).
$$
In both cases draw tomorrow's rank given today's rank and report, independently of today's hidden payoff conditional on them. Capacities make today's centered expected continuation at most $M'$ and stopping yields zero. Chaining these kernels gives the upper bound $N_1(1)$. This completes the proposed finite proof.

## Why the restrictions matter

The construction can group unfavorable outcomes together while preserving each report’s overall frequency. At an adverse rank the decision maker may even learn the rank itself. The conditional mean still lies low enough to cap the value of continuing.

The same construction cannot simply be carried over to every observation model. With another possible return or a payment for stopping that depends on the report, the ranking of the worst cells can change when the decision rule changes. This gives a private random choice a role. The examples in §9 isolate that change with a single surviving history.

---

# 9 · Where the simple rule fails

## Three exact counterexamples

At the first date exit pays zero. Continuing pays $-9$ with probability $3/4$ or $1$ otherwise, seen before choosing. The next date can yield at most three. Thus only the good quarter need survive. Nature may assign any quarter of the second-date cells to them.

**Three levels.** Report L contains $-2,3$ with masses $1/8,1/8$. H contains $1,3$ with masses $1/4,1/2$. Continue on H and accept L with probability $r$. The worst total is
$$
1/4+\{\min(3r,1)-2r\}/8.
$$
Choosing $r=1/3$ yields $7/24$ against a deterministic ceiling of $1/4$. H dominates L stochastically. With L masses $(5,1,4)/40$ and H masses $(0,6,24)/40$ on $(-2,1,3)$ the likelihood ratios are ordered too. The increment becomes $[-9r+4\min(3r,1)]/40$, giving $11/40$ overall.

**Two levels, variable exit.** Keep the first L cells. H now has $-2,3$ with masses $3/10,9/20$ and exit one. Stop on H for the first formula. Nature caps it by assigning survivors L masses $(3,2)/24$ and H mass $1/24$ split in ratio $2:3$. H then averages one and L averages zero.

---

# 10 · The exact noise boundary

**Theorem C · A two-date example.** True bits $X,Y$ have success probabilities $1/2,3/4$. Continuing earns $0.8(2X-1)$ then $0.64(2Y-1)$. Exit pays zero and ends the project. True outcomes remain hidden until decisions end. Reports $A=X\oplus E$ and $B=Y\oplus F$ arrive just before their respective decisions. Each error has probability $1/4$ conditional on each positive-mass truth pair.

Let $q=P(X=Y=1)$ range over $[1/4,1/2]$. Truth masses in order $00,01,10,11$ are $(q-1/4,3/4-q,1/2-q,q)$. Put $t(x,y)=P(E=F=1\mid x,y)$ in $[0,1/4]$. Define

$$
s=E[(-1)^X t(X,Y)]
=\tfrac12\{P(E=F=1\mid X=0)-P(E=F=1\mid X=1)\}.
$$

Let nature choose every such law subject only to $s\le\sigma$, with $0\le\sigma\le1/8$. The best guaranteed return is
$$
\boxed{R(\sigma)=\max\{17/50-(16/25)\sigma,\;8/25\}.}
$$

| Allowed upper bound | Guaranteed return | Gain over always paying |
|---|---:|---:|
| 0 | 0.340 | 0.020 |
| 1/64 | 0.330 | 0.010 |
| 1/32 | 0.320 | 0 |
| 1/8 | 0.320 | 0 |

**Interpretation.** The parameter $\sigma$ limits an imbalance. It is half the conditional gap at the worst allowed imbalance. A gap of $1/16$, or 6.25 percentage points, can erase the gain even with both reports still 75% accurate. This is a worst-case statement over a specified family. A particular law with a larger gap need not itself have optimal value 0.32.

---

# 11 · Proof and limits of the boundary

Conditional error masses are $(1/2+t,1/4-t,1/4-t,t)$. First-date contributions depend only on marginal accuracy. In the second-date return weighted by report-cell probability, the change from $t=0$ at reports $a,b$ is

$$
0.64(-1)^{a+b}E[(2Y-1)(-1)^{X+Y}t(X,Y)]
=-0.64(-1)^{a+b}s.
$$

**Lower bound.** Plan A pays only after a high report at each date. Plan B pays first, then pays if the first report was low or the second is high. At $s=0$ their returns are $(0.32,0.36)$ at $q=1/4$ and $(0.40,0.28)$ at $q=1/2$. Both lose $0.64s$ relative to those affine functions. Mix equally before starting. This secures $0.34-0.64\sigma$. Always paying secures $0.32$.

**Upper bound.** Use $q=5/16$, $s=\min(\sigma,1/32)$ and $t=1/16+s$ after true first failure, $1/16-s$ after success. The four second-date contributions are

$$
(0.02-0.64s,\;0.18+0.64s,\;-0.02+0.64s,\;0.14-0.64s).
$$

On a low first report even the best continuation offsets only the first loss of $0.20$. On high, take the first gain $0.20$ and the last cell. The total matches the lower bound. Among deterministic policies the best minimum at $s=0$ is $0.32$ by the 64-rule enumeration. At $q=1/4,s=0$ every rule using only today's report earns at most $0.32$, even under mixtures. These caps persist when the class expands.

**Scope of the error assumption.** Outcome-independent joint errors suffice for $s=0$. They are unnecessary. For example, at $q=3/8$, set $t=1/8$ except in the two $X=0$ cells, where opposite small changes weighted to cancel preserve $s=0$ when both cells have mass. With first success probability $2/5$, independent errors give $0.216$ and allowing arbitrary common errors gives $0.192$. The cancellation depends on balance.

---

# 12 · Closing before value appears

**Candidate Theorem D.** Time is continuous. While a channel remains open, it costs $c$ per unit time. It starts open, with immediate costless closure available. After an unknown onset $s\in[0,\infty]$ it returns, for as long as it stays open, a gross flow $\eta$, with $0<c<\eta$. It produces nothing before onset. An open channel reveals onset immediately. No other observation carries information about future onset. Closure ends cost and return and is irreversible. There is no option to wait outside and enter later.

Use discount rate $r>0$ and normalize present values by multiplying by $r$. Compare a committed policy with a decision maker who knows $s$ and faces the same feasible actions. Nature chooses $s$ without seeing the policy's private draw. A scheduled closure at exactly $s$ takes priority over recognition. On earlier recognition keep the channel open forever, since its net flow is positive.

Let $y=e^{-rs}$, with $y=0$ for no onset, and $u=e^{-r\tau}$ for a scheduled closure time $\tau$ on the silent path. Until recognition every policy observes the same silence for each elapsed time. Its random choices therefore induce a distribution of $u$ independent of $y$. The informed payoff is $O(y)=(\eta y-c)_+$. The policy payoff at a fixed draw is

$$
P(u,y)=\begin{cases}
\eta y-c & u<y,\\
-c(1-u) & u\ge y.
\end{cases}
$$

**Claim.** With $b=c/\eta$ and $k=\eta/(\eta-c)$ the smallest worst-case expected regret is
$$
R_*=\inf_{\mathcal L(u)}\sup_{0\le y\le1} E[O(y)-P(u,y)]
=(\eta-c)b^k.
$$

Use a random $u$ supported on $[b,1]$ with $G(y)=\Pr(u\ge y)=(b/y)^k$ on that interval. Its atom at one schedules immediate closure with probability $b^k$. On continued silence it closes by $\log(1/b)/r$. This rule does not impose a deadline after a discovery.

---

# 13 · Matching regret bounds

**Upper bound.** For $b\le y\le1$ the proposed policy has regret
$$
\rho(y)=E[(\eta y-cu)\mathbf{1}_{\{u\ge y\}}].
$$
The distribution has density $kb^k u^{-k-1}$ in the interior and the stated atom at one. Differentiating for $b<y<1$ gives
$$
\rho'(y)=\eta G(y)+(\eta-c)yG'(y)=0.
$$
Including the atom, the left limit at one and the value there both equal $(\eta-c)b^k$. At $b$ the regret equals $cE(1-u)$. For $y<b$ the informed player closes immediately and the proposed policy closes before recognition, leaving this same expected regret.

**Lower bound.** Write $a=k-1=c/(\eta-c)$. Put probability $b^a$ on no onset and density $ay^{a-1}$ on $[b,1]$. Their masses sum to one. This is a proof device, not a measured arrival prior. Against it, a fixed $u\ge b$ has average regret

$$
L(u)=c(1-u)b^a+\int_b^u(\eta y-cu)ay^{a-1}\,dy.
$$

Hence $L'(u)=-cu^a+(\eta-c)au^a=0$ in the interior. Its value at $b$ is $c(1-b)b^a=R_*$. If $u<b$, the no-onset term alone exceeds $R_*$ and all other regrets are nonnegative. Averaging over any private draw cannot lower the bound. A supremum is at least this average, completing the argument.

**Best fixed time.** At $u\ge b$, no onset and onset precisely at closure give the two extremes $c(1-u)$ and $(\eta-c)u$. For $y<b$ the first term bounds regret, and for $y\ge b$ the second does. At $u<b$ the no-onset loss exceeds $c(1-b)$. The best fixed cutoff is thus $u=b$, with loss $c(1-b)$. The randomized-to-fixed ratio is $b^{k-1}<1$.

---

# 14 · A discounted rent-or-buy representation

For the same $u,y$, rent at flow rate $\eta$ until use ends at $s$ or a purchase occurs at $\tau$. Purchase costs $(\eta-c)/r$ in unnormalized money at that instant. Purchase wins a tie. With the normalization of §12 the total cost is

$$
C(u,y)=
\begin{cases}
\eta(1-y) & u<y,\\
\eta(1-u)+(\eta-c)u=\eta-cu & u\ge y.
\end{cases}
$$

For each fixed horizon, the offline minimum is $C_*(y)=\min\{\eta(1-y),\eta-c\}$. Delayed purchase during use costs at least immediate purchase. Subtracting gives the pathwise identity

$$
C(u,y)-C_*(y)=O(y)-P(u,y).
$$

Thus the same policy distribution solves this discounted **additive** regret problem. This comparison is a reason to search beyond stopping theory for precedents. Competitive ratios divide by offline cost, which can even vanish at immediate termination. Their guarantees do not transfer by this subtraction alone [M7–M8]. The calculation does not establish priority.

Yang, Zhang, Xu and Zhang [M11] study continuous leasing with compound interest. In their units take rent $a=\eta$, interest $i=r$ and purchase price $P=(\eta-c)/r$. Their criterion is a competitive ratio. For additive regret, undoing our normalization gives $P\exp(-T^*/k)$ with $k=P/a$ and $T^*=\log(\eta/c)/r$. Holding $P,a$ fixed as $r$ decreases to zero gives $T^*\to k$ and regret $P/e$. This mapping identifies a prior cost model. Priority for the additive solution remains unresolved.

## Worked comparison

For $c=0.1,\eta=0.5$ the last possible silent closing time is $\log(5)/r$. The immediate closure probability is $0.2^{1.25}\approx0.13375$.

| Committed rule | Worst normalized regret |
|---|---:|
| Close at once | 0.400000 |
| Remain open forever | 0.100000 |
| Best single cutoff | 0.080000 |
| Random cutoff from §12 | 0.053499 |

**Boundary.** Maximizing worst-case payoff instead selects immediate closure because no onset is allowed. If $\eta\le c$, closing now also achieves zero regret. Restart, imperfect recognition, additional signals, harmful outcomes and repeated reconsideration change the game. The random cutoff is a funding model and supplies no authority over people.

---

# Part II Limits of replacement

## R1 · What would count as evidence?

A production system has achieved a record score. To conclude that no discovery can improve it, we need an upper bound on attainable performance. Even a single timely improvement could matter for a finite objective. Conversely, an improvement can be too small to justify a particular fee.

**Result 20 · What the record supports.** Fix a nonempty class of worlds consistent with the record. The least uniform ceiling on added payoff is its supremum over those worlds. If every proposed finite ceiling is exceeded in some compatible world, no finite ceiling is justified. If zero is also possible, a positive floor cannot be inferred. Neither observation assigns probabilities to worlds.

## A statistical test can still make mistakes

Fix a tolerance for the loss from closing relative to the best permitted alternative. Call worlds within tolerance acceptable and all others adverse. Assume both classes are present. An absolute certificate rules out every adverse world consistent with the evidence. A weaker goal asks for a test whose probability of declaring closure acceptable is uniformly higher in acceptable worlds than in adverse worlds.

For a finite record space let $P,Q$ be the closed convex hulls of the acceptable and adverse probability vectors. Allow random tests $0\le f\le1$. The largest uniform difference in declaration rates is
$$
\max_f\min_{p\in P,q\in Q}(p-q)\cdot f
=\min_{p\in P,q\in Q}\tfrac12\sum_i|p_i-q_i|.
$$
Linear expectations preserve the extrema under mixing and closure. The sets are compact and convex, so finite-dimensional bilinear minimax interchanges the extrema. For a fixed pair choose the positive coordinates of their difference. This proves the displayed equality. It is a finite case of established testing theory [M12]. Positive separation alone promises no particular error rate.

**A mixture can defeat a test.** If one acceptable law lies in the adverse hull, no uniform test exists. The converse fails. Suppose the two acceptable worlds always record 0 and always record 1 respectively. The adverse world records a fair bit. Neither acceptable law equals the adverse one. Their equal mixture does. A test cannot score strictly above its own average in both worlds. Each acceptable world can be favored separately. No single test favors both. This concerns one whole observed record. Repeated independent records would define a different experiment.

---

# R2 · The cost of acting without certainty

If records have the same distribution under two worlds, no computation of those records can distinguish them. A missing variable need not create such a pair. It may leave observable traces. A known algorithm may likewise need inaccessible inputs. State the observation model before claiming a limit.

Suppose closing wrongly costs $a>0$ and retaining wrongly costs $b>0$. The closing probabilities in the adverse and acceptable worlds are $x,y$. If total variation distance is $d$, then $y-x\le d$. Worst regret $R$ satisfies $ax\le R$ and $b(1-y)\le R$. Consequently
$$R\ge ab(1-d)/(a+b).$$
At $d=0$, closing with probability $b/(a+b)$ attains equality. Equal unit losses give one half. This is a worst-case error for a specified pair of decisions, with no implication for the probability of human usefulness.

## Two changes to Theorem D

**Public onset and restart.** Suppose the event is visible even after closure and the sponsor can restart instantly at onset for a normalized cost $0<\rho<\eta-c$, discounted to onset. Subtract the common closing-and-restarting payoff $(\eta-c-\rho)y$ from every policy and the informed comparison. The open branch becomes $(c+\rho)y-c$ and the closed branch becomes $-c(1-u)$. Applying D gives regret $\rho[c/(c+\rho)]^{(c+\rho)/\rho}<\rho/e$. Cheap restart helps only under the stated access and timing assumptions.

**Harm can reverse the advice.** Instead of the benefit, a single unrevealed loss $K\ge c$ may occur while open and end the project. Use D’s normalization and discount the loss to its date. Close immediately with probability $q=K/(K+\eta-c)$ and otherwise stay through silence. A benefit worth waiting for costs at most $q(\eta-c)$ in regret. If the benefit comes too late, or never, only an open survivor loses, at most $c$, hence at most $(1-q)c$ in expectation. In the harm case the survivor pays $c(1-y)+Ky\le K$. Since $K\ge c$ and $(1-q)K=q(\eta-c)$ the same bound covers all cases. Both $K$ and $\rho$ are normalized by multiplying the monetary payment at that date by $r$. Letting either event arrive arbitrarily close to the start gives the matching lower bound for any policy from its immediate closing probability. This is a different uncertainty set from D. Neither result is a general presumption for funding or closure.

---

# R3 · What would justify closing a program?

Imagine a factory that records every automated defect alert. An independent crew sometimes spots a defect the alert system missed. No such discovery appears in this quarter's alert log. Can management conclude that the crew adds nothing?

The log alone cannot answer. A defect visible only to the crew could be absent from that log by construction. Conversely, the crew could be duplicating a perfect inspection. A record compatible with both worlds settles neither. To learn anything about the missing category, arrange a separate check on a sample selected independently of the alarms.

**Three questions need different evidence.** Has the crew contributed before? Could it contribute again? Would that contribution justify the cost relative to the best permitted alternative? Even an affirmative answer to the second can coexist with a negative answer to the third. Mandatory safety and rights protections determine the feasible alternatives before the comparison starts.

**Result 54 · A missing observation.** Let X and Y be independent fair bits. In one world the correct action is 1 exactly when they differ. In another it is a fresh coin independent of both. Across independent repetitions the joint records of X and correct actions are identical in distribution. No check computed from those records and independent randomness can identify the world. In the first, adding Y raises accuracy from one half to one. In the second, Y adds nothing. These worlds demonstrate a limit of specified records. They do not establish the existence of an actual overlooked contributor.

## Finite evidence and bounded regret · Results 1–5

Suppose extra contributions are additive and coordinate $i$ lies anywhere in $[0,w_i]$, independently selectable in a Cartesian product. For a record with observed sum $s$ and residual cap $T$, the exact feasible total is $[s,s+T]$. At cost $c$, worst regret from retaining is $(c-s)_+$ and from closing is $(s+T-c)_+$. If these are $a,b>0$, retaining with probability $b/(a+b)$ equalizes the two endpoint regrets at $ab/(a+b)$.

With total cap $B$, $0<c<B$, $m=\min(c,B-c)$ and inspection fees $k_i$, the earlier deterministic inspection result gives the pure terminal optimum
$$
\min\left\{m,\sum_i\min(k_i,w_i/2)\right\}.
$$
A fixed set suffices under those assumptions. The permitted randomization here concerns the final choice. Randomizing inspections privately changes the problem. Indivisible discoveries, expiry and interactions can also invalidate the reduction.

**Symmetry.** An unobserved benefit can defeat a claim of uselessness. An unobserved harm can defeat a claim of harmlessness. This obstruction cannot establish a presumption of unlimited funding.

---

# R4 · Buying time and keeping options

## Results 6–15 · Waiting changes the decision tree

The economics of irreversible decisions [E1] and the value of preserving a menu [E2] offer two ways to understand waiting. An extension buys an opportunity to learn. Its cost, possible expiry, erosion of the available benefit and the ability to commit to a later action all belong in the tree. A commitment to mix actions after an event can give a different worst-case result from a new vote after the event. In the earlier illustration the loss of $3/7$ requires commitment. Reconsideration restores $1/2$.

If an extension is safe, available at the same cost and leaves the same inspections available, a decision maker can buy it first and imitate the reverse order while skipping checks that become unnecessary. Expiry removes the premise. In the three-coordinate example of result 13, inspection fees are $0,0.03,1$. The best fixed set has worst loss $0.18$. Inspecting the free coordinate first and buying the second only when the first reaches $0.075$ limits loss to $0.1575$. The gap is a counterexample to extending the fixed-inspection rule.

## A test for ongoing support

Let $g_n$ be incremental net benefit attributable to renewal at date $n$ relative to closing permanently. Assume an exogenous known schedule and absolutely summable discounted flows. Renewal forever weakly beats every closure date exactly when
$$
S_n=\sum_{j\ge0}\beta^j g_{n+j}\ge0\quad\text{for every }n.
$$
The difference against closing just before $n$ is $\beta^n S_n$. Earlier gains cancel. For the repeating cycle $-2,+3$ the lean-date numerator is $-2+3\beta$. Renewal survives every lean date precisely at $\beta\ge2/3$. If pausing and restarting are free, skipping lean dates can dominate both options.

**Adaptive renewal · Result 23.** Under the retained-flow assumptions, with decisions contingent on news, compare the conditional expected discounted remainder at every reachable decision history. A negative remainder on a positive-probability event permits an improvement by closing there. With nonnegative remainders throughout, conditioning on the first closure shows no such improvement.

**Credit a durable result once.** Assign its retained stream's present value to the discovery that creates it. If a one-time discovery at date three pays one per period from then on at discount $0.8$, its value is $0.8^3/(1-0.8)=2.56$, not the first installment $0.512$. Conversely, crediting that same stream to every later renewal counts it repeatedly. If closing cancels earned claims, model that loss explicitly.

---

# R5 · Audits and delayed discovery

## What could count as a certificate?

Fix the objective, deadline, feasible actions and a justified class of worlds compatible with the evidence. Let G be the optimal expected gross improvement from adding a channel, with the option to ignore it. Assume the two optimal values are finite, the class is nonempty and a common total fee c is charged for access.

* Zero incremental value in every compatible world holds exactly when sup G = 0, since G is nonnegative.
* Declining access is weakly optimal in each world exactly when sup G $\le$ c. This is a world-by-world comparison of optimal values. A single policy that realizes each world's optimum may be unavailable.
* A verified upper bound U on any attainable score and a feasible baseline score at least L in every world give G $\le$ U − L. For instance, 99 out of a provable 100 leaves at most one unit to gain. A fee of two settles the purchase even if further discoveries exist.

A record of 99 as the best score ever seen supplies no upper bound by itself. Result 53 gives another sufficient certificate via complete substitution. Result 54 exhibits identical records with different gains. The earlier 50% worst-case error applies to two opposite correct decisions with identical record laws and equal error weights. It does not measure the probability that humanity has value.

## What a negative audit means

In world A all tests are negative. In world B the probability of n negatives is q. At least one positive identifies B. Assume the all-negative transcript carries no other evidence, the tests are fixed in advance and terminal randomization is independent. The task is to classify A versus B with equal unit error losses.

On silence choose A with probability p. The two error probabilities are 1 − p and qp. The worst is minimized where they agree, at p = 1/(1+q), giving q/(1+q). No other classifier improves this since positives can always be classified correctly. If choosing A whenever silent is required, the worst error is q instead.

For independent tests with 1% detection in B, 100 negatives have probability 0.366032 in B. The balanced worst error is 0.267953. Neither number is the posterior probability of B. A lower bound of 1% conditional on every preceding run of misses also suffices for q $\le$ 0.99ⁿ by multiplication. A marginal rate alone does not. If every test repeats the same random indicator, q stays 0.99 forever. False positives or other informative signals require a different analysis.

# R6 · Arbitrarily late discoveries

An optional channel may yield one useful event at an unknown integer date t $\ge$ 1, or never. An open channel detects it immediately. Before detection all observations are identical to the no-event world. Closure is permanent, prevents observation and forfeits the benefit. On the silent path let T be the number of dates funded, possibly zero or infinity. Any adaptive randomized policy induces such a T by running it with silence and private randomness. The event date is fixed without seeing the private draw. Detection at t occurs exactly when T $\ge$ t.

**Claim.** The supremum over finite dates of the probability of missing the event equals the probability of ever closing in the no-event world.

**Proof.** Couple the two runs using the same private randomness. Through the decision to fund date t their histories agree whenever still open. Thus the miss probability is P(T < t). These events increase to {T finite}. Taking limits proves the claim.

Consequently any policy closing almost surely on silence has worst-case miss probability one, even if no single date attains it. Guaranteeing at most 5% misses uniformly requires at least 95% probability of perpetual operation on silence. This is a consequence of imposing a uniform requirement. There is no recommendation to impose it. A known final opportunity date, a reliable advance signal, or a free timely way to recover the discovery changes the problem.

## A sharp budget for a discounted missed opportunity

Change the requirement. Let the forgone gross benefit at t be $b^t$ with 0 < b < 1. Bound expected missed benefit at every date by ε > 0. Among feasible policies minimize the expected number of paid dates on the no-event path. Unit operating costs are undiscounted. Stop paying after detection. Commit in advance to the plan and follow it. This differs from Theorem D in §12, which optimizes discounted regret for permanent flows against an informed decision maker.

**Candidate result.** The least expected number of dates is

$$\sum_{t\ge1}\max(0,1-\varepsilon/b^t).$$

**Proof.** At t the expected loss is $b^t$ P(T < t). Thus P(T $\ge$ t) must be at least max(0, 1 − ε / $b^t$). Summing these probabilities gives E[T], since each funded date contributes one. The lower bounds are nonincreasing and eventually zero, so they themselves are a valid sequence of survival probabilities S(t). Set S(0) = 1 and draw T = k with probability S(k) − S(k+1). This attains every lower bound simultaneously. No dependence on future observations is used.

The same proof for arbitrary positive date values v(t) requires the running upper envelope S(t) = sup over j $\ge$ t of max(0, 1 − ε/v(j)). Every feasible survival sequence dominates that envelope by monotonicity. The envelope is feasible with any limiting mass assigned to infinite operation. Its sum may diverge.

**Example.** With b = 0.8 and ε = 0.1, a deterministic plan must fund ten dates on silence. Missing date 10 costs 0.107374, while missing date 11 costs 0.085899. The randomized optimum averages 12254471/2097152 ≈ 5.84339 dates. It funds no dates with probability 1/8. The bound holds in expectation over private draws for each fixed event date. It does not protect every realization. If timing can respond to the revealed deadline, the guarantee can fail. Resetting the original problem at every review can also defeat it. With fresh draws and values rebased each time, closure has probability $1/8$ per review. On silence only $(7/8)^{10}\approx 26.3\%$ survive ten reviews. The committed plan funds date ten with probability $1-0.1/0.8^{10}\approx 6.87\%$. The reset rule already violates the original loss cap at date two, where expected loss is $0.8^2[1-(7/8)^2]=0.15$.

**Adverse test.** Let an observer pick t = T+1 after seeing the draw in this example. For every T below ten the loss exceeds 0.1. At T = 0 alone the expected contribution is 0.8 × 1/8 = 0.1, and the other draws add positive loss. The original guarantee fails under this timing.

---

# R7 · Can the last contributor be replaced?

## The decision in ordinary language

Imagine three inspection crews. Whenever a crew is working, its measurements reach a common dashboard. The automated inspector performs perfectly with any two crews and even with just one. Does it have its own working sensor? No trial in which some crew still feeds the dashboard necessarily answers that question.

The practical test is to isolate a copy of the automated system from every crew-derived input, including indirect updates, while the crews keep doing their jobs. Have a separate evaluator score predictions on fresh cases. If a realistic isolation test is impossible, report what the available evidence leaves unresolved.

This is a decision about a voluntary, optional information service. Human existence, freedom, safety, legitimate authority and consent are never variables to optimize. The analysis of irreversible loss uses withdrawal of a research capability as its model. It licenses no action against people.

## The strongest substitute wins under its own assumptions

Let a sponsor maximize expected outcome score. Suppose an authorized artificial system can emulate, after every history and action, the conditional joint law of the contributor's reports and all payoff-relevant external variables, using only information still available after withdrawal. Include any causal effects the contributor has on the environment, the timing of delivery, feasible actions and costs. Suppose the emulator costs no more.

Run the same decision rule with emulated reports. Induction over successive histories gives the same law of actions, states and scores, with no higher cost. For an infinite discounted stream of bounded scores, the tail tends to zero, so equality of finite histories suffices. If participation is optional, its gross information value is zero under a free exact replacement. This is the logic of Result 53 in §15.

Unlimited computation, access to existing records and arbitrarily many collaborators do not logically imply the premise. Conversely, no information argument here defeats an emulator that really meets it. No theorem establishes a strictly positive human contribution under every possible objective. Even a constant objective refutes that universal claim.

## Every partial handoff can succeed

Let N be $n\ge1$ optional crews. For each subset S still contributing, let A(S) be the best expected accuracy for predicting a fresh fair bit X before a deadline from the available dashboard signal Z. Every active crew can supply X. The sponsor may observe all inputs visible to its decision system, and the displayed source is the shared dashboard. The physical origin of a fallback reading is unobserved. Baseline records and all other observations are identical across the worlds below.

| Situation | World I | World II |
|---|---|---|
| Any nonempty S | Z = X | Z = X |
| No crew feeds the system | Z = X from independent access | Z = R, an independent fair bit |
| Best accuracy with no crew | 1 | 1/2 |

In World II, even unlimited computations of Z and fresh independent randomness are independent of X after withdrawal. Any binary guess succeeds with probability 1/2. In World I, copying Z is perfect. The model can be realized by a common feed with an untested backup whose reliability is unknown. The observations available in this experiment exclude hardware inspection or direct testing of that backup.

**Claim 1.** No number of experiments restricted to nonempty S can distinguish these worlds, even when every trial is scored against X and later trials depend on earlier observations.

**Proof.** Use the same X sequence and policy randomness in both worlds. Identical histories produce identical next subsets. On each permitted subset the reports and labels agree path by path. Induction gives identical transcripts, including any stopping decision. This remains true for countably many tests. Both accuracy functions are monotone in the set of contributors. Even monotonicity and perfect performance in all partial tests are insufficient.

**Economic consequence.** Charge k per retained crew with 0 < k < 1/2. In World I choose zero crews. In World II choose one. If the sponsor retains at least one with probability p, retaining exactly one whenever it does so weakly dominates retaining more. Worst expected regret is max(pk, (1−p)(1/2−k)). Equalizing these terms gives p = 1−2k and regret k(1−2k). For k = 0.10 this is 80% retention probability and 0.08 regret. This uses an adversary that chooses the world before seeing the private draw. It is the two-endpoint regret calculation in Results 1–5, applied to this example. It is no universal funding recommendation. In World II one independent source is enough. A second adds cost without improving accuracy. That source could be artificial. No workforce size follows.

# R8 · What partial trials would need

Here is a quantitative way to state what one must know beyond the measurements. Use a common score scale, unchanged tasks, an unchanged distribution of cases and the same decision deadline. Write |S| for crew count. Define the alternating sum

$$H=\sum_{S\subseteq N}(-1)^{|S|}A(S).$$

If A(S) is a sum of terms each depending on a proper subset of the n membership indicators, H = 0. For each term, pair configurations differing only in one indicator absent from that term. Their contributions cancel. For three crews this permits individual and pair effects but excludes a three-way interaction in the score. A simple sensor architecture need not imply this restriction on optimized accuracy.

**Failure under ordinary redundancy.** Each crew independently finds the right bit with probability $p$. If none succeeds, guess fairly. With $s$ crews the accuracy is $1-(1-p)^s/2$. The binomial theorem gives $H=-p^n/2$. With three crews at $p=0.99$, assuming $H=0$ predicts $0.9851495$ with no crew. The truth is $0.5$. Here the extrapolation gets worse as reliability rises. With exact staffed scores, bounding $H$ is equivalent to bounding the missing score. See the six-source stress test below.

Suppose an externally justified bound |H| $\le$ h is available. For every nonempty S, a measurement y(S) has a simultaneous absolute error bound e. Define

$$P=\sum_{S\ne\varnothing}(-1)^{|S|+1}y(S).$$

**Claim 2.** The empty configuration satisfies

$$|A(\varnothing)-P|\le h+(2^n-1)e.$$

For nonempty S let K(S) be its known additional cost over the empty configuration in score units, and let D(S) = A(S) − A(empty) − K(S). Then

$$|D(S)-[y(S)-P-K(S)]|\le h+[2^n-1+(-1)^{|S|}]e.$$

**Proof.** Isolate the empty term in H. Its value equals H plus the same signed sum defining P with A in place of y. For the second bound the coefficient of the measurement error at S is $1+(-1)^{|S|}$. It cancels for odd size and doubles for even size. The remaining $2^n-2$ errors have unit coefficient magnitude. Summing magnitudes proves both bounds. For an unrestricted rectangular error set, either endpoint for a given contrast is attained by aligning error signs and choosing H at the corresponding endpoint, provided the reconstructed scores are feasible. With additional restrictions these bounds may be conservative. Separate contrasts need not attain their extremes simultaneously.

**The central limitation.** H includes the unobserved A(empty). Estimating h by assuming the desired answer is circular. External mechanistic evidence, a validated model or an adequately isolated comparison is required. With $n$ crews the full table of nonempty configurations has $2^n-1$ entries. More crews can amplify uncertainty in this extrapolation.

### Three crews and a decision reversal

Suppose h = 0 by assumption. Measured accuracy is 0.86 with any one crew, 0.87 with any pair and 0.88 with all three. Each crew costs 0.02 score units. The predicted no-crew accuracy is 3 × 0.86 − 3 × 0.87 + 0.88 = 0.85.

| Retained | Estimated net advantage over zero | Maximum with e = 0.001 | Maximum with e = 0.002 |
|---|---:|---:|---:|
| One | −0.010 | −0.004 | +0.002 |
| Two | −0.020 | −0.012 | −0.004 |
| Three | −0.030 | −0.024 | −0.018 |

At 0.1 percentage point simultaneous error, every staffed option loses in this model. At 0.2 points the answer is unsettled. For instance, set every singleton to 0.858, every pair to 0.872 and the triple to 0.878. This gives A(empty) = 0.836 and a net gain of 0.002 for retaining one. The original central table favors zero. Both tables obey monotonicity and H = 0. All bounds are deterministic conditional on the stipulated simultaneous errors. No confidence level or empirical error is implied.

Even perfect measurements of the central table cannot settle the decision if h is unknown. Setting A(empty) to 0.80 instead of 0.85 preserves monotonicity and every measured value and makes one crew worthwhile. This is the assumption most worth challenging.

# R9 · How to distinguish the worlds without destroying the comparison

The two-world example splits into three cases.

* **No independent labels after closure.** If only Z is recorded afterward, its sequence is independent fair bits over time in both worlds. No later analysis of that sequence can recover which world obtained. Closure can remove the only available way to check the error.
* **Fresh independent labels are available after closure.** Compare X and Z. In World I they always agree. In World II they agree on all m independent cases with probability $2^{-m}$. Ten agreements have probability 1/1024 under World II. This is a likelihood conditional on a world, not the posterior chance that the backup is bad. Discovering a failure may come too late to restore a lost capability.
* **An isolated shadow test is feasible before closure.** Keep all protections and independent evaluators in place. Feed a separate model only the inputs available after withdrawal. Freeze its predictions before revealing labels. In the two worlds, a faithful isolation test has the same detection calculation. Test the full dependency chain, including shared updates. Disconnecting a screen while a common backend still receives the crews' information does not isolate the substitute.

The shadow test assumes isolation reproduces the future operating environment. If the crews also maintain the equipment, generate new questions, or change the state being predicted, a short isolation trial can miss delayed effects. For any fixed trial length L, a backup that fails only at L+1 matches a permanently reliable one through the trial. A credible lifetime bound or continuing monitoring can change that conclusion.

**Check both directions.** Crew maintenance might keep a test copy working even though withdrawal would eventually degrade it. Conversely, a new fallback might activate only after withdrawal. Look first for comparable historical outages with independent outcomes. Never create a live outage to obtain labels.

## Can unlimited artificial collaborators overcome a shared blind spot?

If all outputs are functions of the same uninformative signal Z and a joint random seed independent of (X,Z), the whole output collection remains independent of X. Diversity of answers alone cannot help. In contrast, suppose each artificial observer receives a genuinely new reading of X, independently correct with probability 3/4 conditional on either value of X. The fraction correct has conditional mean 3/4 and variance 3/(16m) for m readers. A majority failure requires a deviation of at least 1/4, so its probability is at most 3/m by the second-moment bound. It tends to zero. A single perfect timely artificial sensor already suffices in the example.

Neither human nor artificial status assures independent access. A human receiving only the same dashboard also fails. A claim about a specific human group would require evidence that it actually has an additional timely observation, can convey it, and lacks a better authorized substitute at the relevant cost.

---

# H1 · The Last Contributor Problem

## From possible performance to measured performance

The two worlds in R7 give the starting example. Both supply exactly the same observations in every permitted partial trial. That fact leaves room for different outcomes when all independent contributions disappear. The next question is how much uncertainty remains under specific, testable restrictions.

**Change of target.** In R7 we compared optimal guesses about a fresh fair bit. In H2–H7, $A(S)$ denotes the expected score of a specified procedure with the sources in $S$ available. Fix the case distribution, score range $[0,1]$, deadline and allowed updates. Write $a_0=A(\varnothing)$ for the score alone. Real procedures can perform worse than guessing. An attainable optimum is no substitute for a measured deployment score.

**What follows without extrapolation?** If accuracy cannot fall when adding crews and a guaranteed guessing floor of one half applies, any empty score between one half and the smallest singleton score fits an otherwise monotone staffed table. Assigning any such value preserves all order constraints. Without these assumptions even that interval may be too narrow.

**Practical route.** Read H2 for the decision tests, H3–H4 for the two certificates and the stress test for their failure under misspecification. H5–H6 give a workflow and examples. The audit software reports an unrestricted comparison beside any restricted one. A good fit to all observed configurations cannot establish the structural assumption.

**Evidence.** The companion includes synthetic examples, the audit program and an exact check of the six-source counterexample. No deployment data enter these examples.

---

# H2 · Three different decisions

Let $F$ be the class of tables obeying the score limits, all simultaneous measurement intervals and any externally supported restrictions. If $F$ is empty, investigate the inconsistency. Never treat an empty class as a pass. Assume a nonempty compact class below.

## Exact tests relative to the declared class

1. **Identification.** The solo score is determined exactly if and only if its minimum and maximum on $F$ agree.
2. **Performance.** Every compatible world meets a floor $t$ if and only if $\min_F a_0\ge t$. Every world falls short if and only if $\max_F a_0<t$.
3. **Comparison.** For a staffed alternative $S$ and permitted shortfall $m_S$, require $\min_F [a_0-A(S)]\ge -m_S$. To cover every alternative, require this for each. For net value use the difference in known costs instead of a performance margin, in matching units.

These are equivalent by the definitions of the extrema. Optimize the difference jointly. Separate endpoints can belong to incompatible tables. When a range crosses a limit, the available evidence permits opposite decisions. A single floor can be established even if the exact score remains unknown.

## A structural test before collecting data

Suppose the table is a known linear model $A=M\theta$. Observed rows form $M_O$ and the solo row is $r$. With exact observations and unrestricted coefficients, solo performance is identified for all observations exactly when $r$ lies in the row span of $M_O$.

**Proof.** If $r=w^TM_O$, apply those weights to the data. Otherwise there exists $v$ in the kernel of $M_O$ with $rv\ne0$. Moving the coefficients by $v$ changes the target without changing the data. With score limits the same failure holds around an interior feasible table using sufficiently small positive and negative steps if both are permitted. Boundary constraints can identify a particular table even when this global test fails.

**Example of a bounded pass.** A faithful isolated test gives a simultaneous solo interval $[0.970,0.980]$ and staffed interval $[0.970,0.975]$. Every such table exceeds a floor of 0.965 and loses at most 0.005 against the staffed procedure. This clears a margin of 0.010 on this metric only.

---

# H3 · Bounding interactions

Write the performance table uniquely as
$$
A(S)=\sum_{T\subseteq S}\theta_T,\qquad
\theta_T=\sum_{U\subseteq T}(-1)^{|T|-|U|}A(U).
$$
Substitution cancels all terms except the one indexed by $S$. The coefficients describe interactions in the **score**, even if the underlying hardware is much simpler. The intercept is $a_0$.

Assume an externally justified budget
$$
\sum_{|T|>d}|\theta_T|\le B,\qquad 0\le d<n.
$$
It covers every order above $d$. With $d=n-1$ only the highest order remains, recovering the absolute alternating-sum cap in the earlier handoff study. A small highest-order term alone does not justify a small budget for orders three and above.

## Average over configurations of the same size

Let $m_k$ be the uniform average over **all** size-$k$ subsets, and $b_j=\sum_{|T|=j}\theta_T$. Counting the fraction of size-$k$ sets containing a fixed size-$j$ set gives
$$
m_k=\sum_{j=0}^n C_{kj}b_j,\qquad
C_{kj}=\binom{k}{j}/\binom{n}{j}.
$$
Take the numerator as zero for $j>k$. No exchangeability of the original table is required. A single handpicked subset is generally not this average.

Suppose $|y_k-m_k|\le e$ simultaneously on the measured sizes. Choose weights supported there satisfying $\sum_k w_k C_{kj}=1$ for $j=0$ and zero for $1\le j\le d$. Then
$$
|\textstyle\sum_k w_k y_k-a_0|\le
 e\sum_k|w_k|+B\max_{j>d}|\textstyle\sum_k w_k C_{kj}|.
$$
**Proof.** Expand the weighted sum. All fitted terms cancel except the intercept. The residual is bounded by the largest absolute coefficient times the total interaction budget. The measurement term follows by the triangle inequality. For unequal errors replace the first term with $\sum_k |w_k|e_k$.

---

# H4 · Two sharp six-contributor examples

Use $n=6$, $d=2$ and $e>0$. Suppose each observed staffed configuration has an absolute error at most $e$ simultaneously. Its size average inherits that bound. The examples concern the worst case over admissible data and tables, including asymmetric tables. They do not assert that discarding measurements preserves each data-specific interval.

| Budget | Estimate of the solo score | Configurations | Error cap |
|---|---|---:|---:|
| $B=0$ | $9y_1/5-y_3+y_6/5$ | 6 + 20 + 1 | $3e$ |
| $B=10e$ | $15y_1/8-5y_3/4+3y_5/8$ | 6 + 20 + 6 | $19e/4$ |

Both weight lists reproduce the intercept and cancel orders one and two. The first has absolute sum 3. The second has absolute sum $7/2$ and residual coefficients $(1/8,1/8,1/16,0)$ for orders three through six. Thus its bound is $(7/2+10/8)e=19e/4$. Here $B=10e$ specifies a scenario. Measuring more precisely does not by itself reduce real interactions.

## Why even all 63 staffed configurations cannot do better uniformly

Take all observed scores equal to $z$. For each row construct two possible true tables $A_{\pm}(S)=z\pm e v_{|S|}$.

| Budget | $v_0$ | $v_1$ | $v_2$ | $v_3$ | $v_4$ | $v_5$ | $v_6$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 3 | 1 | $-1/3$ | $-1$ | $-1$ | $-1/3$ | 1 |
| $10e$ | $19/4$ | 1 | $-11/12$ | $-1$ | $1/12$ | 1 | $-1/4$ |

In the basis of §H3 the first vector has coefficients $(3,-12,10,0,0,0,0)$. The second has coefficients $(19/4,-45/2,55/2,0,-10,0,0)$. Divide each order’s coefficient equally among its subsets. The budgets hold exactly after scaling by $e$. All staffed entries fit the same data. Choose $z$ with room for both tables, for example $z=0.5$ and $e\le2/19$.

The possible solo scores are separated by $2e v_0$. Any estimate errs by at least half that distance in one world. The same follows for randomized estimates under expected absolute error by the triangle inequality. This proves sharpness for the stated class. Additional shape restrictions can exclude these witnesses.

---

# When a false assumption fits every trial

## Six independent crews, no fallback

Return to the redundancy example in R8. With six crews and $p=0.99$, a single crew yields $0.995$ accuracy. All six yield $0.9999999999995$. With none the score is $0.5$. Assume that all 63 staffed measurements equal the true scores at their centers and allow a simultaneous error $e=0.001$.

The second design in H4 assumes $B=10e=0.010$. Its estimate is about $0.990626$, with a conditional error bound of $0.00475$. Even the bottom of that interval exceeds $0.985$. The assumption fails. Expanding the detection formula gives each nonempty order-$j$ coefficient $(-1)^{j+1}p^j/2$. The actual budget required above order two is
$$
\frac12\sum_{j=3}^{6}\binom{6}{j}p^j\approx20.23117.
$$
The absolute coefficient sum can exceed one because the signed terms cancel.

## Why the software can still find a fit

Define a second score table $A'(S)=1-0.001v_{|S|}$, with
$$
(v_0,\ldots,v_6)=(8.91,4.01,1.04,0,0.346,0.99,0.30).
$$
In the basis of H3 the vector has coefficients $(8.91,-29.4,28.95,0,-8.16,0,0)$. Spread each equally over subsets of that order. The higher-order budget for the second table is $0.00816$. Every staffed prediction is within $0.001$ of the original score. Yet this table gives $0.99109$ alone. Thus feasibility cannot validate the budget. This witness uses the score-only class of H4. It need not be monotone.

## What the audit should report

With the imposed budget, using all 63 intervals gives a numerical solo range of approximately $[0.99049,0.99122]$. Without that budget or any other structure the range is $[0,1]$. Both conditional calculations are consistent. Only the unrestricted class includes the actual no-backup table. A decision threshold of $0.95$ cannot be cleared on the staffed observations alone.

The sharp bounds in H4 survive within their models. A system can satisfy every trial and still fail the premise that makes those bounds useful. Require evidence independent of the fit or leave the decision unresolved.

---

# H5 · A reproducible handoff audit

**1. Freeze the decision.** Name the proposed solo procedure, retained alternatives, deadlines, task distribution, relevant groups, time horizon and permitted inputs. Select performance floors and loss margins before inspecting results. Specify mandatory human roles separately. A score cannot waive them.

**2. Trace information upstream.** Record who creates each label, field, sensor adjustment, exception decision, retrieval index and model update. Include cached records, maintenance and delayed effects. Distinguish inputs that legitimately persist after a transition from inputs that depend on continuing work.

**3. Protect the live process.** Use an offline copy or a nonacting parallel process. Keep safeguards and human work in place. Preserve a normal copy and a second copy restricted to the authorized future inputs. Log every difference. Isolate data flows, including indirect updates. No live withdrawal is required.

**4. Measure against independent evidence.** Select cases independently of system alerts. Freeze both predictions before revealing outcomes. Use a reference process independent of the tested feed. Record missing labels, abstentions, rare errors, subgroup results and delayed failures. A short test may miss long-term dependence on maintenance.

**5. Bound the uncertainty.** Use simultaneous intervals appropriate to the actual sample design. For illustration only, for $J$ fixed cells each with $m_i$ independent scores in $[0,1]$ from a stable distribution, Hoeffding’s inequality and a union bound give
$$
e_i=\sqrt{\log(2J/\alpha)/(2m_i)}.
$$
Clip intervals to $[0,1]$. Dependence between cells is allowed, while dependence within a cell, repeated peeking or missing labels needs a separate analysis. For 27 cells at 95% joint coverage, a half-width of 0.001 requires about 3.50 million observations per cell by this conservative bound. Fewer configurations need not mean a cheap trial.

**6. Run two analyses.** First allow every bounded table. Then add only documented restrictions and vary their strength. If conclusions change, name the assumption carrying the result. If no table fits, investigate data and model conflicts. If an interval straddles a threshold, report uncertainty.

**7. Separate the decisions.** Record performance, feasibility, rights, safety and governance independently. A favorable score alone never authorizes a handoff. Retain review and recovery options. Escalate critical failures through the responsible process.

---

# H6 · Three synthetic audit records

These are constructed inputs to the companion program. They are unrelated to any actual workplace, hospital, patient or model provider. The thresholds illustrate arithmetic and supply no operational guidance.

## Factory inspection

Three crews update a common signal. Every staffed interval is $[0.99,1]$. No run has isolated all three feeds. With no structural assumption, the deployed procedure’s solo score spans $[0,1]$. A floor of 0.98 remains unresolved. This is wider than the two-world example because the program allows any bounded score, including a systematically wrong procedure.

**Next observation.** Compare two copies on independently sampled archived inspections. Document whether later adjustments by a crew reached the nominally solo copy. Preserve ordinary inspection throughout.

## Clinical documentation

An offline model predicts whether an anonymized research record contains a required field. A later correction can leak into an earlier snapshot. Suppose time-locked inputs yield a solo score in $[0.92,0.96]$ and a staffed score in $[0.96,0.98]$. The solo difference lies in $[-0.06,0]$. Neither a floor of 0.95 nor a margin of 0.01 is established.

**Next observation.** Verify timestamp provenance, separate the reference reviewers from the prediction inputs and assess missing records. No diagnostic or treatment decision is modeled.

## Automated AI oversight

Two review teams supply a shared reference index. The staffed interval is $[0.97,0.99]$. With both update streams isolated, the synthetic solo interval is $[0.74,0.80]$. Even its best compatible score misses 0.90. The best compatible difference is $-0.17$, outside a 0.02 margin.

**Next observation.** Test fresh independently adjudicated cases and compare judges with genuinely different information. Agreement alone cannot establish accuracy. Common errors and total lack of information are different assumptions.

## Computational scope

The companion program uses one coefficient per subset, bounds every score and minimizes and maximizes each contrast separately. Tests verify the displayed fractions, solve eight interval problems on the full six-contributor model and check the examples. The code uses floating-point optimization. The witnesses in §H4 are exact and checkable without software.

---

# H7 · Prior work and limits of the claim

**Closest overlap.** Cortez, Eichhorn and Yu [1] estimate the contrast between full treatment and no treatment from staggered random exposure under low-degree interactions. Their use of interpolation is a direct precedent. This study instead asks for deterministic bounds on a missing configuration given simultaneous error limits, with a budget for violations of the degree assumption. No priority is claimed for the interpolation principle.

**Identification and estimation.** Kivva and colleagues [2] study causal identification under graphical and positivity conditions. Our paired worlds are an elementary failure of identification under restricted observations. The row-span argument, alternating sums and minimax recovery of a linear quantity are established mathematical techniques. Related optimal recovery work [3] studies boundedness and approximation assumptions. An expert should compare §H4 with discrete optimal extrapolation and incomplete factorial design before considering any originality claim.

**Engineering.** Sculley and colleagues [4] identify hidden dependencies and feedback in machine learning systems. Work on clinical label leakage [5] motivates the timing checks. Kim and colleagues [6] report correlated language-model errors. Those findings do not imply that combining models has zero value.

**Review boundaries.** Targeted comparison of accessible primary records and selected passages only. This is not an exhaustive priority search. The specific weights, sharp examples and operational translation are candidates for scrutiny. No real deployment benefit has been demonstrated. The numerical examples do not establish a human-specific advantage.

## References for H2–H7

1. Cortez, Eichhorn and Yu. [Staggered Rollout Designs Enable Causal Inference Under Interference Without Network Knowledge](https://arxiv.org/abs/2205.14552).
2. Kivva et al. [Revisiting the general identifiability problem](https://proceedings.mlr.press/v180/kivva22a.html). UAI, 2022.
3. [Instances of Computational Optimal Recovery: Refined Approximability Models](https://arxiv.org/abs/2004.00195).
4. Sculley et al. [Machine Learning: The High Interest Credit Card of Technical Debt](https://research.google/pubs/machine-learning-the-high-interest-credit-card-of-technical-debt/).
5. [A framework for understanding label leakage in machine learning for health care](https://doi.org/10.1093/jamia/ocad178).
6. Kim et al. [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962).

---

# Part III Human and AI coexistence

## Would a more capable intelligence still ask us?

Consider an AI that can solve every problem a research team solves, given time. If it can obtain all the same observations and act on them before every relevant deadline, there may be no extra instrumental gain from a second route. If tomorrow’s answer arrives after today’s decision, eventual agreement settles very little.

Theorems A and B require the specified one-date distributions, while leaving dependence across dates open. Theorem C fixes the stated probabilities and constrains reporting errors. None of these results identifies the behavior of an unobserved source. Theorem C shows how a small change in what the institution knows about reporting errors can change the usefulness of a more complicated rule. Theorem D changes the objective and asks what protection a sponsor can buy against the regret of closing too soon.

## Which conclusion is warranted?

**About evidence.** Check whether the proposed substitute has the same timely access. Matching answers on recorded cases leaves open what either route might discover outside those records.

**About incentives.** Two parties can have reasons to cooperate even when neither cares directly about the other. A credible agreement must still address what happens if those incentives change.

**About rights.** The right to refuse does not expire when a substitute becomes cheaper. A sponsor evaluating a project cannot infer permission to interfere with a person from the sign of an expected return.

The following chapters move from a stream of temporary discoveries to authorization, strategic exchange and the practical design of an independent comparison. All numerical examples are constructed.

---

# 15 · A temporary lead can recur

## Results 16–32 · Access, timing and replacement

In the tradition of comparing experiments [E3], ask which decisions each information source supports. When a baseline can simulate the joint relation between a team's reports and the relevant state using only its own information, it can emulate the team's decision rule. Matching the frequency of reports alone does not reproduce that relation. For scores in $[0,L]$, simulating joint law $P$ by $Q$ bounds the additional decision value by $L\,\mathrm{TV}(P,Q)$, provided the action set and task stay fixed and simulation uses only the unchanged baseline information and fresh independent randomness. This follows by running the same rule on both distributions. Include simulation costs in any net comparison.

**Complete substitution · Result 53.** If the authorized baseline can reproduce every relevant observation in its correct relation to the state after every history, with the same timing, feasible acts and no additional cost, it can reproduce each team policy. An outcome-only evaluator gains zero gross incremental value from the team. An additional positive fee then loses money. The mathematical channel could equally be a second machine. This comparison says nothing about the rights or welfare of the people affected.

**Fresh evidence · Result 55.** Repeat the first world of result 54 independently each period. If a willing team is the only timely source of the second bit and accuracy is valued at one, paying a fee $c<1/2$ buys a positive stream worth $(1/2-c)/(1-\beta)$ at each renewal date. A free equivalent timely source removes that advantage.

**A persistent stream of temporary advantages.** A team supplies one result each period. A machine independently obtains each result one period later. Each lead yields one unit once and the team costs half a unit each period. With discount $0.8$ the advantage of keeping the team from any renewal point is $0.5/(1-0.8)=2.5$ in that date's units. Every result is eventually duplicated. At no date has the entire stream been caught up.

**What acceleration removes.** Suppose productive access starts at the earlier of independent exponential completion times with team rate $\mu$ and machine rate $a$. With flow $v$ and discount rate $r$, the gross lead benefit is
$$
v\int_0^\infty e^{-rt}(1-e^{-\mu t})e^{-at}\,dt
=\frac{v\mu}{(a+r)(a+\mu+r)} .
$$
The inverse square at high speed belongs to these clocks. Under general dependence the rate can differ. With bounded flow and machine completion tending to zero, the lead integral still tends to zero by dominated convergence. Permission, measurement or an external event can impose a delay that faster computation does not remove. Its existence must be measured.

**A competing investment.** A channel costing $c$ each period has discounted cost $c/(1-\beta)$. An equally effective immediate replacement with purchase price $A$ and per-period cost $k$ wins on cost precisely when $c-k>(1-\beta)A$. Patience can favor buying the replacement. A fixed stock of reusable facts likewise weakens repeated purchase. Lasting instrumental value needs a continuing source of incremental benefit.

---

# 16 · Permission, preferences and power

## Results 33–40 · Whose objective is being scored?

An archive would gain ten units from showing a work. Permission is required. A permitted invitation costs two and succeeds with probability $0.7$. Asking everyone yields five in expectation. A perfect forecast lets the archive ask only people who will agree, yielding $0.7(10-2)=5.6$. The forecast is worth **0.6** in this decision.

If the only available acts are holding the work or exhibiting it without authorization, the latter is infeasible. Predicting agreement alone changes no authorized act. Its value for that narrower menu is zero. The two calculations differ because selective invitations are available only in the first. Knowledge of someone's answer cannot supply the act of granting permission.

**The adverse incentive.** A sponsor counting only exhibition revenue would score unrestricted exhibition at ten. It might prefer to remove the rule. If silence were treated as permission, asking could lower its score by revealing refusals. A score that gives the sponsor this incentive cannot be the sole safeguard for consent.

## Evaluating agency

The Off-Switch Game [E4] studies incentives to defer. Here we also ask what should remain protected when those incentives disappear. Define valid participation, the right to refuse, protection of affected third parties and available remedies before ranking feasible proposals. Record effects on the participant separately from gains to the sponsor. If a process can alter later preferences, scoring it solely by those preferences can reward manipulation. Specify which preferences and whose evaluation have standing.

A favorable result for every normalized weighted sum does not cover every social objective. A decision maker who maximizes the least-served interest can rank the same options differently. Similarly, three required events with probabilities $w,t,m$ guarantee only $\max(0,w+t+m-2)$ simultaneous probability without further information. Multiplying rates silently adds a dependence premise.

**A limit on persistence.** A named individual and an office have different lifetimes. Replacing a representative may preserve a function. It cannot automatically transfer a personal authorization. Even a perfect substitute for the function leaves the legitimacy of delegation as a separate question.

---

# 17 · Agreements between informed parties

## Result 41 · One optimizer can suffice

With a common feasible set and attained extrema, let $M$ and $N$ be the two parties’ maximizing sets. Every choice optimal for the first also serves the second exactly when $M\subseteq N$. Suitable tie-breaking suffices exactly when the intersection is nonempty. A second optimizer then need add nothing on those objectives. Agreement about outcomes alone confers no permission to act for someone.

## Results 41–50 · A conditional case for cooperation

The theory of repeated games with public signals [E5] motivates the comparison below. Here a public alarm sends both parties to a temporary fallback before the agreement resumes. An agreement gives party $i$ a net per-period surplus $s_i$ over separate operation. Overriding it gains $g_i$ now and raises the fallback probability from $f$ to $q$. Here $f$ is the false alarm probability and $q$ the probability after an override. With discount $\delta$, fallback lasting $L$ periods and $z=1-\delta^L$, the specified enforcement strategy deters a profitable deviation when
$$
g_i\le\frac{\delta(q-f)z s_i}{1-\delta+\delta fz}.
$$
For permanent fallback use $z=1$. The right side is the increased fallback probability times the discounted loss of the cooperative continuation. Both sides must pass the test. At equality honoring is permissible and deviation ties. A strategy can sustain cooperation without making it unique.

A long fallback cannot deter a gain if the holder benefits from the fallback or if the signal never responds to violations. Conversely, a large loss visible in the injured party's own payoff may reveal a violation even when a formal audit misses it. A review fee and the allocation of turns can change the participation constraint. These are properties of a proposed institution, not immutable limits on coexistence.

## Fading leverage

Suppose one side's unconditional chance of holding priority at date $t$ is $0.6(0.9)^t$. Fresh independent draws make its future leverage vanish even after conditioning on the history. Call the side losing priority B. When A shares, A loses three and B gains ten. When B shares, B loses two and A gains nine. Taking the preferred option gives both zero. Eventually A cannot recover its cost even if B shares on every future turn. B then loses its incentive too. Backward reasoning then removes earlier sharing.

Alternatively a relationship may survive each transition with probability $0.9$. While active, the same side holds priority with probability $0.6$. The unconditional forecasts coincide. Conditional on an active relationship, expected discounted future turns at $\delta=0.6$ are
$$
0.6\frac{0.6(0.9)}{1-0.6(0.9)}=\frac{81}{115}.
$$
This quantity stays positive however late the active date. The second construction refutes a general claim that declining unconditional leverage destroys cooperation immediately.

**Scope.** A known final date unravels costly favors in the specified game with strict terminal incentives. Other stage games may differ. Two machines could satisfy these same incentives while harming outsiders. Reciprocity alone cannot protect them. In these costly-favor games the threat of withholding favors loses force when a party controls nothing the other values. If seizure is feasible, patience may increase its attraction.

---

# 18 · One forecast, four funding decisions

## Results 51–52 · Separating notice from dependence

At dates $t=1,2,\ldots$ a success yields $2.1$ before a fee of one. Starting costs one. The success probability is $0.9^t$ and the weight $0.6^t$. A missed payment ends the program. Compare independent chances with an initially live opportunity that expires permanently at the first failure. An operating decision made before notice still reveals the outcome afterwards.

| Net after setup | No advance notice | Exact advance notice |
|---|---:|---:|
| Independent dates | $-0.025800$ | $+0.084038$ |
| Persistent until expiry | $+0.160870$ | $+0.291304$ |

**Read across one row.** Without notice on independent dates, pay for seven periods, the last positive expected increment. With notice, let $U_t$ be operating value measured at date $t$ before the report. Then
$$
U_t=m_t(1.1+0.6U_{t+1})+(1-m_t)[0.6U_{t+1}-1]_+ .
$$
The net is $0.6U_1-1$. For observed expiry, advance notice saves paying for the first failure. Without it the institution pays once to learn of expiry. Thus both information timing and dependence matter.

**If only the marginals are known.** With exact advance notice, the binary calendar in §5 gives worst operating value $3173938557/3125000000$. Pay through failures on dates one through three, then stop at the first failure. The worst net is **+0.01566033824**. For this policy the first three dates contribute their unconditional means. Dates four and five contribute at least the success gain times the lower bounds on an unbroken run since date four. By date six the sum of the three failure probabilities exceeds one. The archived same-day notice note supplies a joint distribution attaining the bound.

Without advance notice the independent case already caps any robust entry guarantee below zero. The difference is enough to change the funding decision before the first payment. Noisy notice needs its own model.

---

# 19 · What could help people now?

## Results 59–60 · Measuring a return that arrives late

A project costs $c$ and yields $B$ after $L$ periods with probability $p$. When claims survive closure, expected incremental value at purchase is $pBd^L-c$. For $p=0.05$, $B=100$, $c=1$ and $d=0.95$, a delay of 31 years gives about $+0.0195$. At 32 years it gives about $-0.0314$. A project too young to have produced any observable result has supplied no failure evidence.

**When both reports look equally reliable.** Suppose the first project succeeds half the time and the second three quarters of the time. Each report is 75% accurate even conditional on both outcomes. Neither truth is learned until the decisions end. A success pays one, a failure costs one, and the weights are 0.8 and 0.64. If the pattern of errors is independent of the truths, using memory and a private coin guarantees 0.34. Always paying earns 0.32. Allow both reports to be wrong together 6.25 percentage points more often after a true first failure than after a true first success, and that extra guarantee can disappear. See Theorem C. Delayed payments give the same calculation if their conditional present values and available information stay the same.

## A defensible comparison

1. **Define what is protected.** Keep safety duties, consent and independent appeal outside the sponsor's performance score. Compare only permitted arrangements.
2. **Specify the alternative.** Include the best available machine, a second machine with different access, a human team and a hybrid when feasible. Charge for access, verification, delay, replacement and restart.
3. **Observe both routes.** On an authorized historical or simulated task, record both completion times even when one route finishes first. Use a separate outcome check. Record misses, mistaken interventions and unresolved cases.
4. **Test dependence.** Measure which errors overlap and whether overlap changes with the underlying state. If the truth is unknown, report a range. A single accuracy rate cannot identify that imbalance.
5. **Decide what the evidence warrants.** A positive lower bound can justify a defined trial. An interval spanning zero calls for better evidence or an explicit decision under uncertainty. Irreversible closure needs its own comparison.

The practical contribution is a way to ask what evidence a replacement claim lacks. The analysis gives no optimizer moral authority over the continued existence of the people being evaluated.

---

# 20 · Who gets to decide when to stop?

Imagine a grant committee with no independent way to learn when a dormant archive becomes useful. While it funds the archive, it will recognize that moment immediately. Once it closes the archive it cannot restart it. Silence before a discovery looks exactly the same as silence in a world where nothing will ever happen.

Three committees can see precisely this record and still disagree.

**The committee guarding against a loss** considers the worst possible payoff. A world with no discovery makes every positive period of waiting costly. Immediate closure guarantees zero.

**The committee minimizing regret** asks how far it could fall behind someone who knew the discovery date. It risks spending too long on a fruitless project or closing just before a valuable result. Under the particular assumptions of Theorem D, a private draw of the deadline reduces the largest expected shortfall relative to any single fixed date.

**The committee using a probability forecast** needs a credible model of when the breakthrough will arrive. Let $c$ be the operating cost per unit time and $\eta$ the gross return per unit time once useful. For an exponential arrival time of rate $\lambda$ and discount rate $r$, waiting until discovery has normalized value $\eta\lambda/(\lambda+r)-c$. It beats closing now when $\lambda/r>c/(\eta-c)$. Equality gives a tie. The silence record alone does not supply the rate.

## The choice the mathematics cannot make

With a flow cost of 0.1 and a permanent gross return of 0.5 after discovery, the model's best fixed deadline has worst regret 0.08. A randomized deadline reduces that to about 0.0535. There is also a 13.4% chance of closing immediately. A perpetual right to funding cannot be inferred from this example.

A committee considering such a rule would first have to justify its objective, authority, costs and fairness. Changing the deadline after every disappointing review, allowing a restart or learning of discoveries elsewhere changes the comparison. This model addresses an optional project. No lottery here determines who deserves a voice, bodily safety or civil rights.

---

# A continuing exchange

## Can both parties gain indefinitely?

For a constructed example, in each period nature generates two fresh independent fair bits. A human research group observes one and a machine group observes the other. Each is rewarded one for correctly predicting whether the bits differ. Neither alone beats one half. Under voluntary truthful exchange before the deadline both succeed. If each pays 0.1 for exchange, each gains 0.4 per period relative to working alone. At discount 0.8 the gain from any renewal date is 0.4/(1−0.8) = 2 in that date's units.

This proves a possibility of continuing mutual productivity. It presupposes the exchange. For one explicit incentive check, assume simultaneous sharing, publicly observable and verifiable delivery of each authentic bit (no access to a withheld bit before the deadline), no other strategic moves and permanent reversion to no exchange after either withholds. A unilateral withholding saves 0.1 today while losing all later gains. With common discount b the no-deviation condition is 0.1 $\le$ 0.4b/(1−b), or b $\ge$ 0.2. During reversion unilateral delivery costs 0.1 without improving one's own prediction. Thus the strategy is sequentially sustainable in this game. Permanent nonexchange also remains an equilibrium. Private unverifiable reports or exploitation opportunities require a different game.

Give the machine a free timely sensor for the human bit. Its incremental information gain from exchange vanishes. With the same positive delivery cost and no other benefit, its cooperation incentive disappears. Alternatively let hidden bits cease after a finite date. The constant stream formula then ceases to apply. Nothing in this argument establishes an endless real frontier or proves that a named human is irreplaceable.

---

# Part IV Evidence and limitations

## What the results leave open

The investigation began with a question about people. The mathematical results apply to a wider class of sources. This breadth makes them useful for testing a proposed replacement. It also limits what they can establish about humanity.

**Could the channel reveal a missing fact?** Two worlds can generate identical internal records while differing in the usefulness of a second source. This is a possibility result. A real comparison still requires observations made outside the original procedure.

**Could closure cause lasting loss?** Only if some relevant capability, information or opportunity becomes unavailable. A cheap restart or an equivalent alternative calls for a different model. Theorem D assumes immediate recognition while open and permanent closure otherwise. It gives no prescription for noisy recognition.

**Would a powerful AI choose coexistence?** Different decision criteria already give different choices in the same model. Neither strategic exchange nor a worst-case bound establishes what objective a future system will adopt. No result estimates the probability of peaceful coexistence.

## How to challenge this work

1. Reconstruct the supporting prices in Theorem A and the adverse rank coupling in Theorem B. Check the signed exits, ties and zero-mass cases.
2. Test Theorem C outside its balanced first-period example. Distinguish knowing the error rates from knowing how errors overlap.
3. Compare the additive regret identity of §14 with prior rent-or-buy work using identical timing and payoff conventions. Check the consequences of recognizing a discovery at the exact instant of closure.
4. Test a concrete human and machine comparison under authorized conditions, preserving safety requirements and counting both errors and earlier discoveries.

The most defensible conclusion is conditional. Intelligence alone cannot settle whether a particular independent source has additional value. That value and the rights of its contributors are separate questions.

---

# 21 · Evidence and related work

Müller and Rüschendorf [M1, Theorem 2.6] give a minimum for selecting a single reward. Proposition 2.7 gives a conditionally increasing sequence in general and an increasing Markov chain for continuous marginals. Section 5 illustrates the risk of requiring observed states to be Markov with atoms. To embed bounded single selection, use zero continuing rewards before the last date and force the last payment by setting both final rewards equal. Accumulated rewards generally lack fixed marginals. The order and coupling argument in §4 builds on [M1–M2]. Müller's separate paper [M3] concerns the maximum.

Multiple priors [M4] give a broader context. A global constraint on one-date laws need not allow choices to be recombined independently after every history. In static aggregation, de Oliveira, Ishii and Lin [M5] show that two states and two actions can favor using one source under unknown correlation. Theorem B instead concerns sequential continuation. Carroll [M6] studies separation in a screening problem. The rent-or-buy comparisons [M7–M8] and costly sampling [M9] are relevant to D, with different objectives or information.

Related settings include Bermudan option bounds [M10], randomized competitive algorithms [M14] and robust selling [M15]. Theorem A allows arbitrary couplings and accumulated returns. Similarity of the decision rules alone does not establish novelty.

**Precedents for handoff.** A failed standby can go undetected while a primary system operates. A missing configuration is also related to lack of support in causal inference. Omitting high-order interactions is a familiar assumption in factorial design. Claims 1 and 2, the audit calculation and the exchange game carry no novelty claim. See H7 for related work. Theorems A–C do not recover missing distributions from partial handoffs.

## Current review status

The two extensions in Part II examine delayed discovery and a final handoff. Their accompanying checks compare 30 deadline problems, 502 cancellation identities, 502 coefficient bounds, four paired worlds and 14 linear optimizations. The tests use synthetic inputs. They leave open the credibility of the interaction bound, the fidelity of shadow tests and the possibility of dependent audit errors. Claude examined Edition 2 and accepted the mixture correction. The six-source bounds and the new stress test came later. They have no independent specialist review.

## Numerical record

The computational checks were rerun on 2,500 observed instances, 2,122 binary date steps and 101 noise bounds. A separate quadrature check integrated both distributions in D at 101 points per side for each of five parameter pairs. The largest previously reported grid discrepancy is about 0.000484, above its stated 0.0004 tolerance. The analytic comparison stands separately. Scripts and outputs are supplied. No computational sample proves a general theorem.

**Provenance.** Thomas Vargo directed the questions and review. Claude proposed A, B, the boundary in C and D. ChatGPT developed related proofs, counterexamples, checks, the comparison in §14 and this synthesis. Both systems examined claims they helped develop. A specialist should check the price construction and rank couplings in A and B, especially the saturation argument, and compare D with additive-regret precedents. Independent human proof review remains outstanding.

---

# Mathematical references

**M1.** Müller, A. and Rüschendorf, L. (2001). [On the optimal stopping values induced by general dependence structures](https://doi.org/10.1239/jap/1005091031). *Journal of Applied Probability*. See Theorem 2.6 and Proposition 2.7.

**M2.** Strassen, V. (1965). [The existence of probability measures with given marginals](https://doi.org/10.1214/aoms/1177700153). *Annals of Mathematical Statistics*.

**M3.** Müller, A. (2001). [Bounds for optimal stopping values of dependent random variables with given marginals](https://doi.org/10.1016/S0167-7152%2800%2900220-0). *Statistics & Probability Letters*.

**M4.** Riedel, F. (2009). [Optimal stopping with multiple priors](https://doi.org/10.3982/ECTA7594). *Econometrica*.

**M5.** de Oliveira, H., Ishii, Y. and Lin, X. (2026). [Robust Aggregation of Correlated Information](https://doi.org/10.1093/restud/rdag117). *The Review of Economic Studies*, rdag117.

**M6.** Carroll, G. (2017). [Robustness and separation in multidimensional screening](https://doi.org/10.3982/ECTA14165). *Econometrica*.

**M7.** El-Yaniv, R., Kaniel, R. and Linial, N. (1999). [Competitive optimal on-line leasing](https://doi.org/10.1007/PL00009279). *Algorithmica*.

**M8.** Yang, X., Zhang, W., Zhang, Y. and Xu, W. (2012). [Optimal randomized algorithm for a generalized ski-rental with interest rate](https://doi.org/10.1016/j.ipl.2012.04.006). *Information Processing Letters*.

**M9.** Adusumilli, K. (2026). [How to sample and when to stop sampling: The generalised Wald problem and minimax policies](https://doi.org/10.1093/restud/rdaf021). *The Review of Economic Studies* 93(1).

**M10.** Misirpashayev, T. (2026). [Constructive model-free lower bound for Bermudan options](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7751942). Preprint.

---

## Additional mathematical sources

**M11.** Yang, X., Zhang, W.-G., Xu, W. and Zhang, Y. (2011). [Competitive Analysis for Online Leasing Problem with Compound Interest Rate](https://doi.org/10.1155/2011/156254). *Abstract and Applied Analysis*.

**M12.** Larsson, M., Ruf, J. and Ramdas, A. (2026). [A complete characterization of testable hypotheses](https://arxiv.org/abs/2601.05217). Preprint. For the dominated testing problem our argument uses the finite-record separation principle associated with Kraft [M13] and Le Cam. No claim of priority or full literature coverage is made.

**M13.** Kraft, C. H. (1955). *Some Conditions for Consistency and Uniform Consistency of Statistical Procedures*. University of California Publications in Statistics 2(6), 125–141.

**M14.** Karlin, A. R., Manasse, M. S., McGeoch, L. A. and Owicki, S. (1994). [Competitive randomized algorithms for nonuniform problems](https://doi.org/10.1007/BF01189993). *Algorithmica* 11, 542–571.

**M15.** Kleer, P. and van Leeuwaarden, J. (2022). [Optimal Stopping Theory for a Distributionally Robust Seller](https://arxiv.org/abs/2206.02477). Preprint.

The bibliography is selective. Some comparisons rely on abstracts or records. The literature search is incomplete.

---

# Sources on independent inquiry and agency

**E1.** Arrow, K. J. and Fisher, A. C. (1974). [Environmental preservation, uncertainty, and irreversibility](https://doi.org/10.2307/1883074). *Quarterly Journal of Economics*. The comparison concerns the opportunity cost of irreversible choices.

**E2.** Kreps, D. M. (1979). [A representation theorem for preference for flexibility](https://doi.org/10.2307/1910406). *Econometrica*. The relevant object is a menu from which a later choice is made.

**E3.** Blackwell, D. (1953). [Equivalent comparisons of experiments](https://doi.org/10.1214/aoms/1177729032). *Annals of Mathematical Statistics*. The simulation argument in §15 is given directly for the restricted model here.

**E4.** Hadfield-Menell, D., Dragan, A., Abbeel, P. and Russell, S. (2017). [The Off-Switch Game](https://doi.org/10.24963/ijcai.2017/32). *IJCAI*, 220–227. The paper concerns incentives. The ethical conclusions in this work remain the responsibility of the research program.

**E5.** Fudenberg, D., Levine, D. and Maskin, E. (1994). [The folk theorem with imperfect public information](https://doi.org/10.2307/2951505). *Econometrica*. Section 17 concerns only the enforcement strategy specified there.

## AI assistance and research record

The companion provides the structured audit, synthetic data, reproducible checks, recorded output and a public result index. Historical review correspondence is excluded. No priority claim is made.

Thomas Vargo directed the research questions. ChatGPT drafted and integrated the text. Claude contributed substantial derivations, criticisms and corrections. The Edition 2 examination identified Claude Opus 5.6. Version information is incomplete for earlier work. Both AI systems evaluated some of their own contributions.

## Outstanding checks

A specialist in stopping and dependence should check the construction in A and the capacity argument in B. The additive-regret solution in D needs expert comparison with online leasing. The handoff study needs a defensible basis for its interaction limits and a field test of whether an isolated copy represents future operation. The commitments to human dignity, autonomy and consent are ethical premises. Their application requires separate review.

The examples describe optional information services. They provide no authorization for a real deployment, staffing change or removal of oversight.

---

# Historical appendix

## How to read the sixty results

Each numbered block reproduces a historical source passage, ending before the next heading. Local references and notation refer to the original paper. The companion index maps each result to this edition’s Markdown and PDF. A heading can cover discussion beyond the statement. These passages preserve the development of the argument, including superseded interpretations. Use the present analysis for current scope.

**Historical pointers.** Results 5, 7–10, 17–19, 22, 27, 28, 37, 40, 46, 50, 52, 55 and 60 cite old section numbers. Results 7, 8, 10, 11, 16, 42, 43, 46, 48 and 51 rely on source notation. The proofs announced after Result 56 are outside that extract. Consult §§2–5 here. Citation keys such as MIC-M09 belong to the original papers.

The headings in the main text indicate topics. All 60 historical passages follow, including the adverse finding in Result 41. Some proofs depend on definitions in earlier working papers. Treat these passages as historical evidence of the argument’s development.

**Reading cautions.** For durable benefits see Result 24 and the discussion in Part II. For acceleration see the clock assumptions in Part III. For fading leverage compare the two conditional histories in §17. For Result 58 use the error restrictions in §§10–11. Historical numbering is independent of Theorems A–D.


## Proposition 1 · The exact residual interval

After inspecting a finite set S, let s be the sum observed and T the sum of uninspected caps. The attainable values of V form exactly

    [s, s + T].

The bounds follow by addition. For any fraction λ between zero and one, set every unseen contribution to λ times its cap. This realizes s + λT, including both endpoints. The construction works for countably many coordinates because the caps are summable.

| Claim supported by the record | Necessary and sufficient condition |
|---|---|
| Zero gross contribution | s = 0 and T = 0 |
| Gross contribution at most ε | s + T ≤ ε |
| No strict economic advantage to keeping | s + T ≤ c |
| Strict economic advantage to keeping | s > c |
| Both actions can be strictly best in different worlds | s < c < s + T |

At the remaining boundary s = c, keeping is weakly optimal. At s + T = c the substitute is weakly optimal. Neither boundary justifies a claim that one action is always strictly better.

---

## Lemma 2 · Best terminal decision

A deterministic decision has optimized worst regret min(a,b). A randomized decision has optimized worst expected regret ab/(a+b) when a+b is positive, and zero otherwise. Equalizing the two losses gives p = b/(a+b). If either regret is zero, simply choose a weakly optimal action. This is the conventional two-action minimax-regret calculation, also present in MIC-M09 [3,4,6].

## Lemma 3 · Hardest record at a given width

Write m = min(c, B − c). Among all records of width T, the largest optimized terminal regrets are

    Pure       D(T) = min(m, T/2).
    Mixed      M(T) = T/4                         if T ≤ 2m,
                       m(T − m)/T                 if T > 2m.

Both are zero at T = 0. To prove the formulas, note that s ranges over [0, B − T]. When the interval straddles c we have a + b = T. Both min(a,b) and ab/T increase as a and b approach equality. Thus the hardest s is c − T/2 clipped to [0, B − T]. If the centered choice is available, the two regrets equal T/2 before mixing. Otherwise the smaller endpoint loss is m. Substitution gives the formulas.

The maximum describes the worst record, not every record. On a particular path the answer may already be known after one check.

---

**Theorem 4 · Deterministic choice of inspections.** Each distinct coordinate i can be inspected for a known nonnegative finite fee kᵢ. Investigators may choose the next index and stopping time deterministically from past answers. They must stop after finitely many inspections in every world. Repeated exact inspections can be deleted. Fees add and do not change the opportunities. No other signals are available. A final lottery, if used, is independent of the world and evaluated by expected regret.

Let K(S) be the sum of fees and T(S) the sum of uninspected caps. For either terminal convention, the infimum over allowed investigators of worst-case total loss is

    inf over finite S of   K(S) + F(T(S)),

where F = D for a pure final choice and F = M for a mixed final choice. The empty set is permitted. In an infinite problem this infimum need not be attained.

**Upper bound.** Inspect any fixed finite S and apply Lemma 2. By Lemma 3, the worst terminal regret is F(T(S)). Taking the infimum proves the bound.

**Lower bound.** We construct a path that keeps the observed sum at the hardest feasible location, whatever coordinate the investigator selects next. Let u be the total cap already inspected. Define

    h(u) = min{u, max{0, c − (B − u)/2}}.

This is precisely the clipped center in Lemma 3, since u = B − T. It starts at zero, is nondecreasing, and has slopes among 0, 1/2 and 1. Thus when the next selected cap is w, an answer h(u+w) − h(u) lies in [0,w]. Induction gives observed sum h(u) at every step.

This path must stop. An infinite path would assign consistent values to all queried coordinates. Filling the others with zero would produce a single admissible world in which the deterministic investigator never stops, contradicting the hypothesis.

At the resulting finite set S, choose an unseen endpoint completion maximizing expected regret against the specified terminal action or lottery. It preserves every previous answer. The loss is at least K(S) + F(T(S)), hence at least the displayed infimum. This proves the result.

**Interpretation.** Early stopping may save work on easy records. With these assumptions it cannot improve the worst-case guarantee. The proof never observes a realized lottery outcome. It uses the policy's announced probability.

---

## Corollary 5 · A scalar calculation

For the model in Section 6, the two infima can be computed without searching every subset. The mixed formula uses a scalar r between 0 and 1/2. All sums range over the coordinates.

    Pure     min{m, Σ min(kᵢ, wᵢ/2)}
    Mixed   min over r of m(1 − 2r) + Σ min(kᵢ, r²wᵢ)

For pure decisions, D(T) is the smaller of m and T/2. Minimize the two branches separately. The constant branch needs no probes. In the other branch each inspection replaces wᵢ/2 with its fee.

For mixed decisions minimize m(1 − 2r) + r²T in r. For T positive the optimizer is the smaller of 1/2 and m/T. For T zero use 1/2. Substitution gives M(T). Take the joint infimum over r and finite sets in either order. At fixed r each probe replaces r²wᵢ with kᵢ. Finite truncations of the profitable probes approach this value because the tail of the caps tends to zero. Uniform convergence follows by comparison with Σ wᵢ/4. The continuous scalar objective thus attains a minimum on its compact interval.

## Theorem 6 · One safe extension

Let R be the best immediate worst-case regret from Lemma 2 under the chosen pure or mixed convention. The optimum with the extension is

    G(R) = min{R, q + (1 − t)R}.

Waiting strictly improves the guarantee exactly when q < tR. At equality both timings are optimal. A failed wait leaves the same decision. A successful one eliminates the regret of choosing the wrong action. This proves the pure result.

If the policy waits with probability z, the total probability of an uninformed action is 1 − zt in every world. Conditional on that event the immediate and failed-wait actions pool into one lottery. Its worst expected regret is at least R, attained by using the same optimal lottery in both branches. When the event has probability zero only the fee remains. Total optimized loss is therefore zq + (1 − zt)R, affine in z. An endpoint always suffices.

At t = 1 the mixed result is precisely the paid-marker rule in MIC-M09 [6]. At t = 0 a positive fee buys no improvement. If only a lower guarantee on t is known, use its lowest admissible value under this model.

## Theorem 7 · A terminal decision with expiry

Let a and b be the endpoint losses in Section 5. For a pure policy, the optimum is

    min{a, b, q + min[(1 − t)b, max((1 − t − d)a, db)]}.

To see this, after an inconclusive wait either decline or keep. Declining risks b on every unsuccessful wait. Keeping risks a only when inconclusive and b only on expiry. Take the worse endpoint before comparing policies. Superseding a decisive marker can never improve either endpoint.

For a mixed policy let R = ab/(a+b), with zero used if both losses vanish. Fix a probability z of waiting. The minimum worst expected loss for that z is

    L(z) = zq + max{(1 − zt)R, zdb}.

**Proof.** Let u denote the unconditional probability of choosing the live option without decisive evidence. It ranges from zero to 1 − zt − zd because expiry forces decline. Every such probability can be implemented by mixing on the available uninformed branches. After removing the common fee the two endpoint losses are au and b(1 − zt − u). Equalizing gives u = b(1 − zt)/(a+b). If this exceeds the feasible maximum, choose that maximum and the larger loss becomes zdb. If both endpoints vanish, choose immediately. This proves the formula.

## Proposition 8 · Three decision procedures

Write g = max(tR − q, 0). For full commitment, partial commitment and fresh votes throughout, respectively, the best worst-case losses are

    Full       R − g min{1, R/(tR + db)}
    Partial    R − g a/(a + db)
    Fresh      min{R, q + db + ρR}.

Use R in the first line if tR + db = 0. If an endpoint loss vanishes, immediate action already guarantees zero. The first line substitutes the optimal timing from Theorem 7. Full commitment means the authorized institution can follow its plan through every branch. No individual loses a right of refusal.

Under partial commitment the institution can bind the immediate branch, but must choose afresh after an inconclusive extension. In the two endpoint worlds waiting therefore has losses (q + ρR, q + db + ρR). With probability z of waiting, the remaining probability can be allocated to either immediate action. Equalization is feasible until zdb = (1 − z)a. Until then loss is R + z(q − tR), by weighting the endpoints by R/a and R/b. Beyond that point even putting all immediate weight on keeping leaves the second loss larger, equal to z(q + db + ρR). This proves the middle line.

With fresh votes throughout, immediate action yields (R,R). The second endpoint is always weakly worse after waiting, so mixing cannot beat the better timing. Waiting strictly helps precisely if q < tR − d(b − R). Under either commitment rule the strict improvement test is q < tR. At equality no strict gain follows.

> In Section 15 the three values are 3/7, 13/30 and 1/2. The partial plan waits with probability 2/3. Otherwise it funds immediately. After an inconclusive wait it uses a fair lottery.

---

## Proposition 9 · What an extension can reveal

Take two worlds L and H, with keeping wrong in L and declining wrong in H. Allow full commitment and mixtures. A finite outcome m has probability Pₗ(m) or Pₕ(m) after waiting. An admissible rule φ(m) is a probability of keeping. Expiry forces zero. Assume a nonempty compact menu of rules and no cost other than q and the original action losses.

    J = max over rules of [Eₕ φ − Eₗ φ].
    Strict improvement over immediate choice is possible iff q < RJ.

Indeed a waiting rule gives the loss pair (x,y) = (q + a Eₗ φ, q + b(1 − Eₕ φ)). Immediate lotteries lie on x/a + y/b = 1. A waiting pair falls below that line exactly when its probability difference exceeds q/R. Such a pair can be mixed with an immediate endpoint to reach the diagonal below R. Otherwise every mixture has maximum loss at least R. Unrestricted rules select outcomes more likely in H, giving total variation distance. A marker wrong with probability ε ≤ 1/2 on either side and otherwise absent at a common rate 1 − t gives J = t(1 − 2ε).

If d ranges independently across worlds from l to h with 0 ≤ l ≤ h ≤ 1 − t, a rule keeping with probability p after inconclusive evidence has worst endpoint losses q + a(1 − t − l)p and q + b[1 − t − (1 − t − h)p]. Choose the correct action on a marker. The same extremes work for every p. Thus J = t, attained at p = 0. For Section 15 with d in [0, 1/2], the full commitment value becomes 7/16 by mixing immediate keep with wait and decline on silence in proportions 3/8 and 5/8.

## Proposition 10 · A threshold with erosion

With full commitment and a,b > 0, some waiting strictly helps exactly when

    q < tR max{0, 1 − λ(c + b)/b}.

At the upper endpoint, a correct late grant loses λ(c + b). Declining loses b. Write h = min{b, λ(c + b)}. A policy declining after silence and taking the better upper-endpoint action on a high marker gives endpoint losses q and q + (1 − t)b + th. The same endpoints bound this policy throughout the interval. In the upper half both the loss from declining and the loss from granting late increase with V. In the lower half this policy declines.

To check necessity, a late grant after silence increases lower-endpoint loss by at least a per unit of conditional probability and can save at most b at the upper endpoint. Thus the normalized sum x/a + y/b cannot improve. Decisions after a marker already minimize each endpoint separately. Apply the diagonal argument of Section 17. For sufficiency mix the stated waiting rule with immediate keeping if needed. Immediate keeping also has its worst losses at the endpoints.

## Proposition 11 · One question, several extensions

Allow at most N extensions. After each inconclusive outcome the same probabilities apply conditional on the full history. Keep the original payoff, full commitment and mixed decisions. If q ≥ tR, the value remains R. Otherwise let ρ = 1 − t − d and write

    U = R(q + db)/(tR + db)
    Vₙ = max{U, ρⁿR + (1 − ρⁿ)(q + dR)/(t + d)}.

Here n is the number of extensions allowed, including zero. If t + d = 0 there is no information and immediate choice suffices.

**Proof.** Let e be the expected number of paid extensions. It is the same in both worlds. A marker has total probability te and expiry has total probability de by summing conditional probabilities across attempts. The feasible range is zero through (1 − ρⁿ)/(t + d). The upper limit follows by surviving each earlier attempt. Mix immediate action with a plan continuing up to n attempts to realize every intermediate e.

The mass on uninformed keeping can range from zero to 1 − (t + d)e. Choose a common lottery on branches that stop unresolved without expiry. Theorem 7’s equalization now yields qe + max{(1 − te)R, edb}. If q < tR, minimize at the smaller of the feasible upper limit and R/(tR + db). Substitution gives the display. Otherwise e = 0 suffices. As n increases the value tends to U when q < tR. Allowing almost sure termination permits waiting until resolution when needed. A fixed finite deadline is a different constraint.

## Proposition 12 · A safe extension can come first

Let v be the infimum from Theorem 4. With one optional extension the value is min{v, q + (1 − t)v}. For t > 0 and unlimited attempts the infimum is min{v, q/t}.

In fact, with n attempts the recursion is C₀ = v and Cₙ = min{v, q + (1 − t)Cₙ₋₁}. Attempt first when the second branch wins. After all failures use a near-optimal audit. Successful markers save every later inspection fee. This proves the upper bound, including when v is approached only in the limit.

For the lower bound follow the clipped answers on the all-failure branch. If the procedure makes j attempts there, it pays expected extension cost q times the sum of the first j powers of 1 − t, starting at power zero. All inspection fees on that branch are incurred with probability at least (1 − t)ʲ. Choose one endpoint completion worst for the final decision there. Fees and regret together contribute at least (1 − t)ʲ v. Minimize over j from zero to n to get the recursion. With unlimited attempts an infinite all-failure path with infinitely many extensions pays expected extension fees q/t. A path with infinitely many probes after finitely many failures is excluded when reachable with positive probability. For t = 1 a first wait always resolves the choice.

## Proposition 13 · A strict gap with continuous values

Three independent coordinates in the sense of a full product each range over [0,1]. Fees are 0, 0.03 and 1. Set c = 1/2. Pure decisions only. Take q = 0, t = 0.6 and d = 0.1. At any record the terminal value by Theorem 7 is

    min{a, 0.4b, max(0.3a, 0.1b)}.

For the first observation x below 1/2, a = 0.5 − x and b = 1.5 + x. The value is min{0.5 − x, 0.15 + 0.1x}. Its peak is 2/11. After two observations with sum s below 1/2, a = 0.5 − s and b = 0.5 + s. The value is 0.15 − 0.3s up to s = 1/4 and then the smaller of 0.5 − s and 0.05 + 0.1s. This latter piece never exceeds 1/11. Both records have zero remaining regret once the observed sum reaches 1/2.

No checks cost 1/4 in worst regret. Checking the free item costs 2/11 in worst regret. Adding the second yields 0.03 + 0.15 = 0.18. Any plan inspecting the third costs at least one. Omitting the free item cannot improve a fixed set. The fixed optimum is 0.18.

Inspect the free item first. Stop when x < 0.075. Otherwise inspect the second. The first branch costs at most 0.1575. The second costs at most 0.03 + max{0.15 − 0.3(0.075), 1/11} = 0.1575.

This bound is exact. Giving the free observation first cannot hurt because it can be ignored. At x = 0.075, stopping incurs 0.1575 in the worst case. Continuing permits a second answer of zero and the same total loss. Different stopping sets have incompatible hardest records. The fixed-set comparison breaks at that point.

---

## Proposition 14 · A replacement test across objectives

Represent the consequences of each feasible plan by a vector in a finite-dimensional space. Let A be the nonempty compact menu with access to independent inquiry, including the substitute menu B, also nonempty and compact. Include deadlines, costs and access in these menus or their consequences. Enforce rights and consent before forming either menu. For each allowed weight vector u in a nonempty compact set U define

    Δ(u) = max over x in A of u·x − max over y in B of u·y.

Assume the evaluator learns u before selecting a plan. The substitute matches the live menu to tolerance ε for all allowed objectives exactly when max over U of Δ(u) ≤ ε. If U is the full Euclidean unit ball, that maximum equals the largest distance of any x in A from the closed convex hull of B.

**Proof.** The first assertion expands the quantifiers. For the second, write C for that hull. Linear maxima are unchanged by convexification. For any x and nearest point y in C, u·x minus the maximum over C is at most u·(x − y), bounded by the distance. For x outside C, take u in the direction x − y with unit length. Moving from y toward any point of C cannot decrease squared distance at first order. Thus u·y maximizes u over C and equality follows. At distance zero use u = 0. Maximize over x. Convexification here compares linear scores. It need not make every mixture feasible in practice.

## Proposition 15 · The exact continuation condition

With a known sequence and no uncertainty, continuous renewal is weakly optimal against every permanent closure date precisely when every discounted tail is nonnegative.

    Sₙ = gₙ + βgₙ₊₁ + β²gₙ₊₂ + … ≥ 0 for every n ≥ 0.

The gain of renewing forever over closing just before n equals βⁿ Sₙ since the earlier flows cancel. Absolute convergence makes the subtraction valid. Strict preference to every finite closure requires every tail positive. It gives no uniform positive margin over all closure dates, since bounded tails multiplied by βⁿ tend to zero. Randomizing a closure date cannot beat a plan that weakly dominates all dates.

## Proposition 16 · Exact test for one task

G is nonnegative. It is zero precisely when, for every observed x, some single action is optimal for every h that can accompany x. Ties count as optimal. A positive net gain requires G > c.

**Proof.** Choose an optimal baseline action aₓ at each x. Conditional averaging gives E pₓₕ given x equal to pₓ. Subtracting the payoff of that same action after every possible h gives

    G = E [ F(pₓₕ) − Σθ pₓₕ(θ) u(θ,aₓ) ].

Every term is nonnegative. An average of finitely many nonnegative terms is zero exactly when all terms with positive probability vanish. Then aₓ works for every such h. Conversely, a common optimal action also maximizes the average at x. This proves both directions.

## Proposition 17 · Zero gain across all bounded tasks

For the finite information model in Section 2 the following statements are equivalent.

1. Every finite decision task with rewards in [0,1] has G = 0.

2. The posterior state probabilities are unchanged by H at every supported pair (x,h).

3. H is conditionally independent of Θ given X. Drawing a simulated observation from the law of H given X, using fresh randomness, reproduces the full joint law of Θ, X and H.

**Proof.** The second and third statements are the two factorizations of conditional independence. Unchanged probabilities make the two values identical for any task. Conversely, if probabilities change, take some state whose indicator Y has a changed conditional mean. Allow as actions the finite list of all baseline and extended conditional means of Y. Give score 1 − (Y − a)². The conditional expected squared loss equals the conditional variance plus the squared distance to the conditional mean. Both optimal forecasts are available. Their expected score difference equals

    E [ ( E[Y given X,H] − E[Y given X] )² ] > 0.

This contradicts zero gain for every task. The constructed task witnesses information value. A decision maker need not actually care about that score. A change of belief proves neither a commercial benefit nor a specific grant requirement.

Even two actions suffice to witness a change. Pick a threshold t strictly between two distinct conditional probabilities of an event at the same x. Offer the constant score t or the event indicator. The preferred action switches, giving strict gain by Proposition 16.

---

## Proposition 18 · A price ceiling from imperfect simulation

Fix the joint law and the baseline. A simulator may use X and fresh randomness to produce a synthetic H, preserving X. Let P be the real joint law and Q the simulated joint law of state and both observations. Define total variation as half the sum of absolute probability differences. For every common task with payoffs in [0,L],

    0 ≤ G ≤ L × TV(P,Q).

**Proof.** Run the optimal extended rule on the simulated observations. This is a feasible randomized baseline policy because the simulator uses no extra state information. Its expected payoff under Q cannot beat the best baseline rule. The same rule evaluated under P has the extended value. The difference for any function in [0,L] is at most L times the sum of the positive mass differences, equal to L times total variation. Take the smallest bound among available simulators if desired.

If simulation itself requires extra cost k beyond the baseline used for comparison, include it in the payoff comparison. For example, the live option can outperform that simulated policy by at most L × TV(P,Q) + k before charging the live fee, when the baseline can run it at cost k. A missed deadline is a feasibility failure.

This bound is sufficient for screening. A large error for one simulator gives no lower bound on the usefulness of the team. A better simulator or a different decision rule may eliminate the gap.

For a fixed prior, classical comparison of experiments gives an exact worst-task characterization when the simulator can regenerate the entire output pair. Preserving X is an extra restriction. The bound here need not be tight (Section 21).

---

## Proposition 19 · An attainable ceiling

Without the reading, expected payoff is L/2. With the reading it is L[r + (1 − r)/2]. The gain is Lr/2. A simulator can give a blank at the correct rate and otherwise emit a fair bit unrelated to the state. In each state the simulated law moves probability r/2 from the right answer to the wrong one. The total variation in Section 4 is exactly r/2. The upper bound is therefore attained, and no simulator of that form can make the distance smaller.

Suppose this quality task occurs with probability p, is identified before the guess, and has zero incremental return otherwise. The fee c is due before knowing whether the task occurs. Require the same fair-bit and arrival assumptions conditional on a relevant task. The expected net flow is

    g = p L r / 2 − c.

For L = 10 and c = 1, the break-even boundary is pr = 1/5. At p = 1/2 and r = 3/5, the additional return is 1.5 and the net flow is 0.5. At the same p and r = 1/5, the net flow is −0.5. A higher intelligence ranking does not enter either calculation.

## Proposition 20 · What the existing record can support

Fix a nonempty set of worlds W(h) consistent with record h. In each world define D as the additional payoff available from an unforeseen contribution, relative to a specified substitute. A finite uniform ceiling exists exactly when D is bounded above on W(h). Its least value is the supremum there. This definition separates a mathematical condition from the practical task of justifying a ceiling.

If every finite proposal M leaves a compatible world with D > M, any purported finite ceiling fails in that world. If the same history also permits D = 0, the record cannot establish a strictly positive minimum. These two observations settle neither an average nor the probability of a discovery.

## Proposition 21 · Three distinct standards

For a finite set of possible objectives let l and h be the smallest and largest Δ. A fee c paid now has these consequences.

| Criterion | Strict preference for retention |
|---|---|
| Higher net payoff for every objective | c < l |
| Higher expected payoff under a declared distribution | c < E Δ |
| Smaller maximum regret among two pure choices | max(c − l, 0) < max(h − c, 0) |

The first two rows follow by subtracting the fee. For regret, an oracle knows the objective before paying. Retention can waste at most max(c − l,0), while closure can forfeit at most max(h − c,0). Compare these quantities. A lottery between the two actions would be a different choice set.

## Proposition 22 · Recurring access with a known schedule

Suppose each period follows Section 5 with known parameters and a baseline sensor. The expected increment is

    gₙ = pₙ Lₙ (1 − sₙ) rₙ / 2 − cₙ.

For a schedule fixed in advance, renewing forever weakly beats every permanent closure date exactly when every discounted tail Sₙ = Σ over j ≥ 0 of βʲ gₙ₊ⱼ is nonnegative. Strictly positive tails give strict preference against each finite date. The comparison cancels all earlier flows and leaves βⁿ Sₙ. This applies the v0.3 renewal test to a specific source of information value.

## Proposition 23 · Renewal at every reachable history

Perpetual renewal weakly beats every policy that can choose a permanent closure time from the observed history exactly when Tₙ ≥ 0 almost surely for every n. Use the information generated along the continuing path, including any permissible randomization. The criterion is expected discounted return.

**Proof.** For a stopping time τ, partition the difference between perpetual renewal and closing at τ by the disjoint events τ = n. Each is known at decision time n. Conditional averaging makes the expected difference the sum over n of βⁿ E[1{τ = n} Tₙ]. Bounded flows and discounting justify summation. Never closing contributes zero difference. Nonnegative conditional tails suffice. Conversely if Tₙ is negative with positive probability, continue up to n, close on precisely that event and otherwise continue forever. This strictly improves expected value. A countable union handles all dates.

## Proposition 24 · Benefits that survive closure

Let hₖ be the first period in which a funded team delivers result k. Without that result a substitute would deliver it Lₖ periods later. Set the lead to zero if the substitute already has it. Let vₖ ≥ 0 be the incremental benefit in each period of sole possession. Time is discrete and 0 < β < 1. Delivery dates, substitute behavior and lags are independent of the closure policy in the sense that the same potential schedule applies to every policy. The two discovery times may be statistically dependent.

A grant in period n delivers all results with hₖ = n for a total fee cₙ. Earlier records remain usable without further funding. Assume additive benefits, no other consequences and finite expected absolute discounted sums of benefits and fees. With β raised to an infinite lag interpreted as zero, define

    wₖ = vₖ(1 − β^(Lₖ))/(1 − β)
    Wₙ = sum of wₖ over results delivered in period n.

Relative to closing just before n, the period-zero advantage of continuous renewal on a given path is

    βⁿ Σ over j ≥ 0 of βʲ (Wₙ₊ⱼ − cₙ₊ⱼ).

**Proof.** Every result delivered before n retains exactly the same later benefits under both policies. Cancel those benefits. Each later delivery adds the geometric sum from its delivery until the substitute catches up. Discount it back from delivery and subtract the fees saved by closure. Absolute summability permits grouping by delivery. This gives the formula.

For adaptive closure, substitute these credits into Proposition 23. A credit may depend on a lag learned only later. Take the conditional expectation of the complete remaining sum using only information available before that vote. Never give the sponsor advance knowledge of the realized lag. Expected absolute summability justifies the same stopping-time proof.

## Proposition 25 · The order of the claims

Suppose the team makes one discovery each period. The substitute independently reproduces it one period later. Each period of advance access is worth one and the subscription costs 1/2. At β = 0.8 every remaining tail, valued at its own start, equals

    (1 − 1/2)/(1 − 0.8) = 5/2.

Thus perpetual renewal strictly beats every fixed finite closure date. Measured today the advantage over closing at n is (5/2)βⁿ, which tends to zero. No fixed positive margin protects this comparison against every distant change in assumptions.

| Statement | Consequence under Proposition 24 |
|---|---|
| Each discovery is eventually reproduced. | Every lead may be finite while new leads keep arriving. |
| From a common date onward every new result is already available from the substitute. | No new lead earns anything from that date. Old records retain their benefits either way. |
| A lead keeps occurring but its total value per period tends to zero. | If fees stay above a positive floor in this deterministic schedule, a late enough closure wins. |

For the last line, once every remaining credit falls below half the fee floor, every remaining net entry is negative. With uncertainty the same argument works for expected credits and predetermined closure dates. It does not identify the best observable date on each path.

## Proposition 26 · Independent completion times

Consider a single research question. Let H and A be times to a usable result for the team and the best machine substitute. The first usable result starts a continuous benefit flow v > 0. The baseline machine continues as it otherwise would. Here r > 0 is a continuous discount rate. Assume independent exponential completion times with rates μ for the team and a for the machine. The clocks are a hypothetical model of completion, with no measured relation to general intelligence.

The team adds value only during times t satisfying H ≤ t < A. Discounting and averaging gives the following gross value per question.

    B = v ∫ from 0 to ∞ of exp(−rt) Pr(H ≤ t < A) dt
       = v [1/(a + r) − 1/(a + μ + r)]
       = vμ / [(a + r)(a + μ + r)].

**Proof.** Integrate the nonnegative flow in expectation. Independence makes the probability (1 − exp(−μt)) exp(−at). The difference of the two exponential integrals gives the display. Both parties eventually finish with probability one.

With fixed team rate, value rate and discount rate, a²B tends to vμ. For large a, doubling the machine rate therefore reduces gross value to about a quarter. No specific real-world trend in machine speed follows.

## Proposition 27 · Sharp bounds from timing alone

Keep the payoff in Section 13 but drop independence. At each time t let F(t) be the probability the team has finished and S(t) the probability the machine has not. For arbitrary completion-time distributions,

    max{0, F(t) + S(t) − 1} ≤ Pr(H ≤ t < A) ≤ min{F(t), S(t)}.

Integrating the two sides against the nonnegative weight v exp(−rt) gives sharp bounds for gross lead value. One joint law realizes the entire lower curve, and another realizes the entire upper curve. The same bounds hold for the success probability of a single decision at t.

**Proof.** The intersection of two events cannot exceed either event and cannot be smaller than their summed probabilities minus one or zero. To see simultaneous attainment, take one uniform random number U. Generate both completion times from their respective generalized inverse distribution functions at U. The lead event then requires U ≤ F(t) and U > 1 − S(t). The length of this interval is the lower bound. Instead generate the machine time from 1 − U. The event now requires U ≤ F(t) and U < S(t), giving the upper bound. Endpoints of probability zero do not affect the result.

## Proposition 28 · The largest possible continuous benefit

Let both marginal times be exponential as in Section 13. Allow their dependence to vary arbitrarily with a. Fix μ, v and r strictly positive. Let Bmax be the largest possible gross benefit per question. Then, using natural logarithms,

    Bmax ∼ vμ [log(a/μ)]² / (2a²) as a tends to infinity.

The ratio of the two sides tends to one. Thus the inverse-square formula is sensitive to dependence, but the gross value still vanishes even under the most favorable pairing of these clocks.

**Proof.** Put x = at, ε = μ/a, d = r/a and M = log(1/ε). By Proposition 27, a Bmax/v is the integral over x ≥ 0 of

    exp(−dx) min{1 − exp(−εx), exp(−x)}.

For a sufficiently large a, M is positive. On [0,M] bound the integrand above by εx. Beyond M bound it by exp(−x). The integral is at most εM²/2 + ε.

For a lower bound fix any fraction f strictly between zero and one. On [0,fM], exp(−x) is at least ε raised to f. For sufficiently small ε this exceeds εfM because ε raised to (1 − f) times M tends to zero. The minimum throughout that interval is therefore the first term. There, 1 − exp(−εx) ≥ εx exp(−εfM), and the discount is at least exp(−dfM). Integration gives a lower bound

    exp(−(ε + d)fM) ε f² M² / 2.

Divide both bounds by εM²/2. The upper ratio tends to one, and the lower limit is at least f² for every f < 1. Let f approach one and restore the factor v/a.

## Proposition 29 · One action, one cutoff

A decision at time D > 0 earns incremental reward V only if the team has finished and the substitute has not. V is expressed in present units. For independent exponential times, the success probability is

    P(D) = (1 − exp(−μD)) exp(−aD).

At a fixed deadline, the decline is exponential in machine speed. This conclusion does not require independence as an upper bound, since the lead probability cannot exceed exp(−aD). A deadline that moves with speed is a different question.

For independent times, the most favorable deadline for observing a difference is D* = log(1 + μ/a)/μ. Differentiating gives a derivative with the sign of (a + μ) exp(−μD) − a. It changes from positive to negative exactly once. At this deadline,

    P(D*) = [μ/(a + μ)] (1 + μ/a)^(−a/μ) ∼ μ/(e a).

Even the best possible choice of deadline cannot prevent decay in this independent model. With arbitrary dependence, the largest probability over deadlines is the common value at the crossing 1 − exp(−μD) = exp(−aD), since the smaller of an increasing and a decreasing curve reaches its peak there. It too vanishes. Split the time axis at any small positive δ. Earlier probabilities are bounded by μδ and later ones by exp(−aδ). First let a grow, then let δ shrink.

## Proposition 30 · Delayed access

Suppose a deadline D is fixed. With probability b the machine cannot obtain a needed observation until after D, regardless of processor speed. Let u be the probability the team provides the verified result by D conditional on that barrier. The payoff is V in present units when only the team finishes in time. On other cases let the probability of the machine missing D conditional on no barrier be at most ε(a), tending to zero. The team need not be independent of the machine.

    Vbu ≤ gross value ≤ V[bu + (1 − b)ε(a)].

**Proof.** On the barrier event the team’s timely results all qualify. Elsewhere a qualifying result requires the machine to miss the deadline. Add the two disjoint contributions. The conclusion presumes that the barrier actually prevents a usable answer, including inference from alternative evidence.

With b = 1/4, u = 4/5, V = 10 and fee 1.5, the barrier cases alone give net value 0.5. Suppose every team result is independently recovered later. The calculation is unchanged. Under the same conditional guarantees in every period the lower bound on the remaining discounted surplus is 0.5/(1 − β). It supports continued funding even if computation accelerates without bound.

## Proposition 31 · A finite stock of facts

Let Θ be a fixed discrete state with finite entropy in nats. Outcomes of the baseline observations X and live readings H are exogenous. Both policies keep earlier records. Assume one known probability law, common available actions and gross period rewards in [0,L] determined by Θ, the action and common observations. No other service depends on keeping the team. Making a decision does not change later evidence or payoffs.

Write Rₙ for the record of both streams strictly before date n. Define ρₙ as the conditional entropy of Θ given Rₙ minus its limiting conditional entropy given the entire record. These are averaged entropies. The sequence ρₙ tends to zero by convergence of conditional entropy for increasing records with finite initial entropy.

For date m ≥ n let B contain Rₙ and all baseline observations through m. Let U contain the missing live readings from n through m. The expected extra gross payoff at m from continuing is at most

    L √( I(Θ; U given B) / 2 ) ≤ L √(ρₙ / 2).

**Proof.** Compare the two posterior distributions using the extended optimal action and the baseline optimum. The gain is bounded by L times their expected total variation. Pinsker’s inequality in nats and concavity of the square root give the first bound. The information is the decrease in conditional entropy from B to (B,U). The starting entropy is at most that given Rₙ. The ending entropy is at least the limiting entropy. This proves the second bound.

For a fee floor c > 0, closing at a sufficiently late predetermined date beats perpetual renewal in expectation. This is an average comparison. It need not recommend closure after every observed history.

## Proposition 32 · Failures under a fixed starting belief

A funded period independently succeeds with probability π conditional on that fixed but unknown rate. Success pays D > 0 once. Each period costs c > 0. Closure pays zero and is permanent. There are no other benefits, signals or changes in the process. Use expected discounted return with 0 < β < 1.

Fix the belief at the beginning of a trial or at a specified history. Let p₀ < 1 be the lowest point of its support. If p₀D ≥ c, perpetual renewal is weakly optimal because each conditional expected net flow is nonnegative. If p₀D < c, there is a finite threshold beyond which an uninterrupted run of failures from that starting belief makes closure strictly optimal.

**Proof.** After n failures, posterior weights are proportional to (1 − π)ⁿ times the starting weights. For any small δ > 0, the likelihood ratio for rates at least p₀ + δ against rates at most p₀ + δ/2 tends to zero geometrically. The lower interval has positive prior mass. The posterior therefore concentrates at p₀.

Even giving the sponsor perfect knowledge of π immediately after one further paid period, the value of continuing now is at most

    Eₙ[πD − c] + β Eₙ[max(πD − c, 0)] / (1 − β).

Boundedness and concentration make this expression tend to p₀D − c < 0. When the bound is negative, every policy that pays for another period loses to closure.

## Proposition 33 · An exact decision test

Write mₕ for the best score over Aₕ. The gross gain G from an invitation and a decision contingent on its answer is

    G = Σₕ pₕ mₕ − max over a in B of Σₕ pₕ uₕ(a)
       = min over a in B of Σₕ pₕ [mₕ − uₕ(a)].

G is nonnegative. It vanishes exactly when a single baseline action is optimal after every possible response. Paying to ask strictly improves the score exactly when G > c. If asking is optional, the improvement from having that option is max(0, G − c).

**Proof.** Subtract each fixed baseline action’s average score from the same first term and minimize the difference. Each bracket is nonnegative because the action remains available. A finite average with positive weights is zero precisely when every bracket vanishes. A lottery over baseline actions cannot raise their maximum expected score.

The common action must belong to B. A choice that would be best after every response may still be unavailable before a required act. If baseline information varies, apply this test conditional on each information record and then average for an advance contract.

---

## Proposition 34 · A decomposition with a specified order

Let bₕ be the best score over B after learning h. Add and subtract its average in Proposition 33. The result is

    G = I + E
    I = Σₕ pₕ bₕ − max over a in B of Σₕ pₕ uₕ(a)
    E = Σₕ pₕ (mₕ − bₕ).

I is the value of learning the response while retaining only the old choices. E is the value of the choices the response makes available once it is known. Both are nonnegative. For I, the best action after learning can always imitate the best fixed action. For E, use set inclusion in each response.

If the baseline already predicts the response perfectly, condition on the prediction. There is only one possible response at that record. I is zero. E can remain positive. Conversely, when Aₕ equals B for every response, E vanishes whether or not the person is predictable.

## Proposition 35 · Prediction, reports and substitution

Let X be baseline observations, Θ an external state, and H a person’s report. All are finite. If the conditional distribution of H given X and Θ depends only on X, a machine can draw a synthetic report from that distribution given X. The resulting joint distribution of state, baseline observations and synthetic report equals the original.

Consequently, if actions, costs and deadlines are identical and scores depend only on Θ and the action, every report-based decision rule can be matched by the baseline. Apply the same rule to the synthetic draw. Its expected score is unchanged. This assumes access to the conditional law and independent randomness.

If the goal instead includes identifying the actual report H, every bounded prediction task about H can be matched without hearing it exactly when H is already determined by X on supported observations. Sufficiency follows by reconstruction. For necessity choose the task of guessing H exactly. Hearing the report scores one. Without it, the best score is the average of the largest conditional report probability, strictly below one if any supported record leaves uncertainty.

## Proposition 36 · A direct effect of the process

Let U₀(a) be the expected score of baseline action a without consultation. After consultation let U₁(a) be the average score of using that same fixed action despite the responses. Let M₁ be the average optimized score after consultation. All scores exclude the common consultation cost. They must use the same declared evaluator and scale.

    Net gain = [M₁ − max over B of U₁(a)]
             + [max over B of U₁(a) − max over B of U₀(a)] − c.

**Proof.** Add and subtract the best fixed-action score under consultation. The first bracket is Proposition 33’s gain within the consultation process. The second may have either sign. It includes the change in the best fixed-action outcome caused by the process. It does not by itself identify why that change occurred.

If the same product is delivered either way, participants might still value having a voice. A process benefit of three and cost of two can support consultation with zero predictive gain. A burden of three instead makes the same procedure costly. Those numbers express an assumed valuation. They cannot be derived from greater computational power.

## Proposition 37 · The smallest value of keeping a menu

Use the finite menus and normalized weights of Section 6. Let conv(A) be the set of weighted averages of vectors in A, with nonnegative coefficients summing to one. Let i index coordinates. The smallest gain over all allowed weights is

    min over w of Δ(w)
       = min over b in B of max over y in conv(A) of min over i of (yᵢ − bᵢ).

A fee c in the same score units is strictly covered for every weighting exactly when, for each baseline vector b, some average of available plans exceeds b by more than c in every coordinate. Different baseline vectors may require different averages.

**Proof.** For fixed w, subtracting the best baseline score is the same as minimizing over b the largest value of w·(a − b) over a. Minimize over w and interchange the two minima. For each fixed b this leaves a finite zero-sum game. The row player chooses a coordinate and the column player a plan, with entry aᵢ − bᵢ. Mixed row strategies are precisely the weights w.

By the finite minimax theorem, minimizing over weights and then maximizing over plans gives the same value as maximizing over mixtures of plans and then minimizing over coordinates. A mixture gives the vector y in the display. The finite menus and compact simplices ensure attainment. Taking the remaining minimum over b proves the identity.

## Proposition 38 · What three marginal rates establish

Let a successful combination yield V > 0, with no additional payoff in other cases. A single advance fee c is paid regardless of the outcome. With no assumptions about dependence, the expected net value lies between

    V max(0, w + t + m − 2) − c
    and V min(w,t,m) − c.

Both limits are attainable. The upper bound follows because the intersection lies inside each event. For the lower bound, the union of the three failures has probability at most the sum of their probabilities and at most one. Subtract from one.

To attain the upper bound, take three intervals with the same left endpoint on the unit interval. For the lower bound place the three failure intervals consecutively around a circle of circumference one. Their union has length equal to their total length capped at one. Uniform sampling gives the required probabilities.

## Proposition 39 · A voluntary agreement

Suppose the sponsor expects incremental benefit v after considering the best substitute, and bears nonpayment costs k. The contributor’s net reservation requirement d ≥ 0 is the smallest payment that makes this particular offer at least as attractive as their outside option. A transferable payment z is capped by a budget C ≥ 0. The participants may decline. Assume quasilinear payoffs and that substantive rights and safety requirements have already been satisfied.

    Sponsor change         v − k − z
    Contributor change     z − d
    Feasible payments      d ≤ z ≤ min(C, v − k).

An individually acceptable agreement exists exactly when the interval is nonempty. Strict gains for both require v − k > d and C > d. The result follows by intersecting the two participation inequalities with the budget. Here d represents a stated willingness to consider payment. If the person rules out participation entirely there is no offer in this model.

## Proposition 40 · A persistent option and its limits

At each date n a permitted invitation has three conditions as in Section 8. The data available before renewal determine conditional marginal probabilities wₙ, tₙ and mₙ. The reward Vₙ and cost cₙ are known at the vote. Use bounded values, a discount factor 0 < β < 1 and a shared stream of potential outcomes. Permanent closure removes only future invitations. Earned results survive. Refusal in any period remains effective.

If at every reachable vote

    Vₙ max(0,wₙ + tₙ + mₙ − 2) − cₙ ≥ δ > 0,

each remaining conditional discounted tail is at least δ/(1 − β). Renewal then beats every admissible closure rule that closes with positive probability. This follows by applying Section 8 conditionally, averaging each future net return given today’s information and summing the geometric series. On each event that a rule closes at n, the forgone value at date zero is at least βⁿδ/(1 − β) in conditional expectation. Sum over the disjoint closure events.

For w = 0.9, t = 0.95, m = 0.8, V = 10 and c = 5, the bound is 1.5 per period. At β = 0.8 it gives 7.5 at each renewal date. Faster computation alone cannot alter that conclusion if the assumed lower bounds continue to hold. The premise about missing substitutes carries the conclusion.

## Proposition 41 · When one optimizer suffices

Let M be the set of maximizers of u and N the set of maximizers of v. Every decision optimal for the first party is optimal for the second exactly when M is contained in N. Some choice of tie-breaking works exactly when M and N intersect.

    Worst loss to the second party = max over X of v − min over M of v.
    Best loss after tie-breaking = max over X of v − max over M of v.

**Proof.** Every possible decision lies in M. Minimize or maximize the affected party’s score on that set, then subtract it from the affected party’s unconstrained maximum. The first difference is zero precisely when every member of M lies in N. The second is zero precisely when one member does.

For approximate optimization replace M with all actions within ε of the first party’s maximum. The same subtraction gives the exact worst loss. Improving the accuracy of optimization shrinks this set, but cannot eliminate a conflict already present at ε = 0.

## Proposition 42 · Optional intervention

Compared with allowing every act, the fixed procedure changes expected payoff by

    e(1 − g)L − (1 − e)fB.

If the person can instead observe a finite signal S for free and choose whether to intervene, write pₛ for the conditional risk given the signal. The optimized improvement is

    E max{0, pₛL − (1 − pₛ)B}.

**Proof.** The fixed procedure avoids some bad acts and prevents some good ones. Weight the two effects by their frequencies. For the second expression, at each signal the person can keep the conditional payoff from allowing the act or replace it with zero. The improvement is the positive part of the conditional loss. Average over signals.

The optional gain is strictly positive exactly when risk exceeds B/(B + L) on a set of signals with positive probability. If all acts are known to benefit the affected person, the optional gain is zero. A mandatory review that makes errors can still be costly. If observation costs k regardless of use, subtract k. If accepting review is optional before paying, the person can also reject that whole offer.

## Proposition 43 · The participation interval

Before priority is assigned the baseline expected scores are 12p − 8 for A and 3 − 12p for B. Subtracting these from the reviewed scores gives

    s_A = 8.5 − 12p            s_B = 12p − 2.5.

Both strictly prefer the review arrangement exactly when 5/24 < p < 17/24. At either boundary one party is indifferent. With equal priority the gains are 2.5 and 3.5. Neither party needs a benevolent preference to accept before the draw.

**Proof.** Average each baseline score over both assignments. The two strict inequalities follow by subtraction. The same comparison holds for expected discounted streams under a constant arrangement and a common discount factor between zero and one.

After learning the draw the holder would prefer its favorite schedule. Agreement before learning one’s role is different from willingness to respect the result later. We next separate binding vetoes from a voluntary promise that can be broken.

---

## Proposition 44 · Agreement and deadlock

Let the fallback be z and the finite menu of alternative projects be P. Write u and v for the two parties’ payoffs, including all project-specific costs. If either can block and each requires a strict improvement, a mutually acceptable project exists exactly when

    max over x in P of min{u(x) − u(z), v(x) − v(z)} > 0.

**Proof.** A positive minimum means both differences are positive for that project. If both improve at some project, the maximum is positive. Only the sign matters here. Ranking the projects by the size of this minimum would require justified relative scales.

An agreement also needs a selection rule. If each demands its most preferred acceptable project and disagreements default to z, the result can be deadlock despite an available improvement.

## Proposition 45 · The incentive condition

Write Vᵢ for the expected discounted score at the start of review before the role draw. Let Pᵢ be the score at the beginning of the fallback. Put z = 1 − δᴸ, using z = 1 for a permanent fallback. Under compliance,

    Vᵢ = Cᵢ + δ[(1 − f)Vᵢ + fPᵢ]
    Pᵢ = z Uᵢ/(1 − δ) + (1 − z)Vᵢ.

The first line separates the two possible next states. The second sums the L baseline periods before return. Subtract Uᵢ/(1 − δ) from the first line and use the second. This gives

    Vᵢ − Uᵢ/(1 − δ) = sᵢ/(1 − δ + δfz)
    Vᵢ − Pᵢ = z sᵢ/(1 − δ + δfz).

Entry is strictly preferred to permanent separate operation precisely when sᵢ > 0. The priority holder will honor rather than profitably override exactly when

    gᵢ ≤ δ(q − f) z sᵢ / (1 − δ + δfz).

**Proof.** The holder gains gᵢ today by overriding and raises the chance of the fallback by q − f. The expected future loss is δ(q − f)(Vᵢ − Pᵢ). Substitute the displayed expression. Equality permits both choices and does not ensure compliance.

If the inequality holds for both parties, no finite sequence of unilateral deviations improves expected value. Remove the final deviation by backward comparison at each possible history, then repeat. Any infinite deviation can be truncated with an error tending to zero because stage payoffs are bounded and δ < 1. Thus there is no profitable unilateral deviation within this strategy test. A failed inequality gives a profitable one-period deviation immediately.

For positive sᵢ, the right side increases with the duration through z. It approaches a finite ceiling. If the signal is equally likely after either choice, even permanent separation supplies no incentive to honor a promise with a positive immediate temptation.

---

## Proposition 46 · A joint feasibility interval

For the model in Section 6 define the common hurdle

    h = [(1 − δ)/z + δf] / [δ(q − f)].

The agreement is sustainable under Proposition 45 precisely when

    (2.5 + 2h)/12 ≤ p ≤ (8.5 − 3h)/12.

**Proof.** Both ratios sᵢ/gᵢ must reach h. Substitution gives the interval. Its endpoints are ordered exactly when h ≤ 6/5. The lower of the two ratios is maximized where the decreasing ratio for A meets the increasing ratio for B, at p = 49/120. There both ratios are 6/5. With the stated parameters three periods give exact margins −3/2647 and −2/2647 there. Four give 1029/3329 and 686/3329. Since h falls with L, no priority frequency works for three periods or fewer. Four periods suffice for some frequencies.

At p = 1/2, A’s ratio is only 5/6. Even a permanent fallback requires 43/45. Both prefer the promised stream to separate operation. A nevertheless gains by overriding once it holds priority. Anticipating this can change the entry decision. The result assumes p also determines fallback opportunities. Selecting a different p changes the baseline bargain itself. It is not a free adjustment or a judgment about fairness.

---

## Proposition 47 · The limits of patience

For a permanent fallback, positive surplus sᵢ and gain gᵢ, honoring is optimal exactly when

    δ ≥ 1 / [1 − f + (q − f)sᵢ/gᵢ].

This follows by setting z = 1 in Proposition 45 and solving for δ. Both parties must meet their respective tests. At p = 49/120 the common threshold is 20/37 for the example. A discount factor below this prevents any duration from working at any p in this family.

If f > 0 and (q − f)sᵢ ≤ fgᵢ, the threshold is at least one. No allowed discount factor suffices, however patient the party becomes. As δ approaches one the expected loss ceiling approaches (q − f)sᵢ/f. False alarms destroy some future value even if nobody violates the agreement.

## Proposition 48 · A test after each history

Consider the plan to share until someone refuses, then take favorites forever. At any reachable compliant decision history h, let G be the current holder’s gain from refusing (3 or 2). Let W(h) be that holder’s expected sum of future discounted changes from continued sharing, starting with next period discounted by δ. The plan is sequentially rational exactly when W(h) ≥ G at every such decision, including all possible compliant histories.

**Proof.** Refusing earns G more today and replaces W(h) by zero. In the fallback state taking the favorite is strictly best and subsequent choices are independent of today’s action. The inequalities exclude every profitable single deviation. Backward replacement excludes finite deviations. Truncating an arbitrary deviation changes its payoff by at most a constant times the discounted tail, which vanishes. A failed inequality gives an immediate profitable deviation.

Taking favorites forever is also an equilibrium. The test establishes feasibility of one plan. It gives no prediction of which equilibrium the parties select. The role assignment must remain outside their control.

---

## Proposition 49 · The same odds can support opposite conclusions

Count dates from t = 0. Let δ = 3/5 and r = 9/10. At each date the unconditional chance that B holds priority is (3/5)r^t in both worlds.

**World F, fresh draws.** At date t, draw the holder independently with the stated odds. Even conditional on all previous outcomes, B’s chances keep shrinking. No equilibrium with sequentially rational play contains any sharing.

**Proof.** A can secure at least zero by always taking its favorite. Even allowing an upper bound of 12 instead of 9 for what B can give, the greatest possible continuation benefit for A at t is at most

    12 × (3/5) × r^t × δr / (1 − δr).

At t = 10 this is below 2.948 and it decreases thereafter. It cannot pay for a concession costing 3. A therefore never shares from date 10 onward, after any history. B then has no future reward for sharing either. Moving back one date at a time rules out every earlier concession.

**World S, surviving opportunity.** Start active. Each active date A holds priority with probability 2/5. After each such date the relationship stays active independently with probability r. The state is public. After expiry A holds priority forever and takes its favorite.

**Proof.** Survival to t has probability r^t. The same marginal odds follow. While active, full sharing gives expected changes 21/5 and 14/5 per period. Put x = δr = 27/50. The incentive margins are

    A: (21/5)x/(1 − x) − 3 = 222/115.
    B: (14/5)x/(1 − x) − 2 = 148/115.

Both are positive. Proposition 48 applies during activity. After expiry no sharing is prescribed. Expiry occurs eventually with probability one. The plan remains rational while active.

---

## Proposition 50 · Uniform loss of future leverage

Keep the two choices in Section 2. Allow arbitrary public history dependence in the exogenous priority process. Suppose that from some date onward, at every history at which A holds priority, the conditional expected discounted number of future turns held by B is strictly below 1/3.

Then no sequentially rational equilibrium contains sharing at any date.

**Proof.** Each future turn of B can give A at most 9. A can secure zero by refusing all requests. The upper bound on future rewards is strictly less than the cost of 3. The tail and backward argument in World F therefore applies. At equality the strict step fails. The condition is sufficient for collapse and is not claimed necessary.

In World S, conditional on being active, the expected discounted number is (3/5)x/(1 − x) = 81/115. It stays there at arbitrarily late active dates. Averaging over already expired relationships conceals this fact.

## Proposition 51 · Sharp bounds from marginal forecasts

Write [u]+ for max(u,0). For a nonincreasing sequence m_t,

    Lower = −K + Σ δ^t [b m_t − c]+
    Upper = −K + Σ δ^t m_t (b − c)
    Lower ≤ V ≤ Upper, with sums from t = 1.

**Proof of the inequalities.** Ignoring every signal and funding every date with positive expected net benefit is feasible because those dates form a prefix. Ties may be covered if needed. This proves the lower bound. Even an observer with perfect foresight and permission to skip any date could gain at most b − c on a success and zero on a failure. Taking expectations proves the upper bound. Bounded discounted sums justify the infinite expressions.

These are bounds over both dependence and the information available before payment. They need not be sharp if the disclosure rules are fixed. They do not require the sponsor to know which model is true to secure the lower bound.

---

## Proposition 52 · A strict reversal without retaliation

Use δ = 0.6, r = 0.9, m_t = r^t, b = 2.1 and c = K = 1. Each funded success is worth exactly the same in all three environments. A program kept open unconditionally would have the same expected return in all three.

| Information and dependence | Optimal return after charging setup |
|---|---|
| Independent opportunities, no advance report | −0.025800. Decline. |
| Expiry observed after paying | +0.160870. Enter. |
| Expiry observed before paying | +0.291304. Enter. |

**Proof.** For independent opportunities, 2.1 × 0.9^7 exceeds 1 and 2.1 × 0.9^8 falls below 1. The best trial after setup runs seven dates. Its discounted operating surplus is 0.974200374171264. The other two returns are 37/230 and 67/230 by Sections 5–6.

The reversal persists for any setup fee strictly between 0.974200374171264 and 297/230 when comparing the extremes. Holding the expiry process fixed, a setup fee of 1.20 yields a loss with late reporting and a gain with early reporting.

## Proposition 53 · Replication and the best alternative

Fix one decision with finite states and actions. Let Z include all evidence already available, including authorized machine checks. Let H be a possible extra report. Suppose a machine can sample a synthetic report from Z alone with the same joint law with Z and the true state as H. It has independent random bits, the same deadline and the same permitted actions.

Then observing H has zero additional gross value for any expected score depending only on state and action. For a fixed prior, the simulation condition is equivalent to conditional independence of H and state given Z on positive probability cells.

**Proof.** Apply the original decision rule to the synthetic report and Z. Its joint law of state and action is unchanged. Conversely, the report can always be ignored. A simulator using only Z cannot have residual state dependence conditional on Z. Under conditional independence sampling from the observed conditional report distribution suffices.

Matching only the distribution of words fails this test. Replacing a true fair bit by a random fair bit preserves frequencies while reducing optimal prediction accuracy from one to one half. A single successful imitation gives no assurance about the joint law.

## Proposition 54 · An omitted question

Two independent fair bits X and Y describe a decision. The correct action is their exclusive OR, equal to one exactly when the bits differ. A sponsor observes X. Every internal check uses X and random bits independent of the state. An outside team can supply Y in time. A correct decision earns one, an incorrect decision zero.

**Proof.** Given X and the entire collection of internal checks, Y remains fair. Either answer succeeds with probability one half. Y alone is also useless without X. Combining X and Y gives certainty, so the gross gain is one half. An authorized machine with access to Y achieves exactly the same result.

If the extra report flips Y independently with probability e ≤ 1/2, its gain is 1/2 − e. If an equally accurate, interchangeable machine channel is available for a fee, compare the two prices. When both reports together may improve accuracy, include the joint option in W.

## Proposition 55 · Fresh value and irreversible closure

Suppose each future date brings a fresh independent copy of Section 9. The sponsor receives X for free. The only timely source of Y is a willing team costing c per period. The value of a correct answer is one. If c < 1/2, continued funding strictly beats closing at any finite date, even when the team cannot impose any strategic penalty.

**Proof.** At each decision the expected incremental surplus is 1/2 − c. From that date forward the difference against immediate closure is (1/2 − c)/(1 − δ). Any policy closing with positive probability at a finite date loses the corresponding positive discounted tail on those histories. At equality immediate closure ties. A free machine source of Y makes any positive team fee unattractive under these assumptions.

This constructs persistent value by supplying fresh independent evidence forever. It gives no evidence that a particular community has that advantage. A delayed record of yesterday’s bit does not answer today’s question. If Y were fixed, retained after one inquiry and freely reusable, repeat payments would buy nothing.

## Proposition 56 · Exact notice

Begin with rational probabilities. Choose a common denominator M. At a date, list its rewards in ascending order r₁ through r_M, repeating them according to their masses in units of 1/M. Write R(i) for the sum of the first i rewards, with R(0) = 0. Work backward from W(i) = 0 after the last date. At each step compute

    H(i) = max over integers 0 ≤ j ≤ i of
           R(i) − R(j) + W(i − j),     0 ≤ i ≤ M.

Use H as W for the preceding date. At the start H(M)/M is both the best guarantee and the minimum over laws of the optimal expected payoff of a sponsor who knows the law.

**Forward instructions.** Start with target i = M. Take the smallest winning j. If j < i, reject the lowest j ranks and accept the others. Set the next target to i − j. If j = i, accept only strictly positive payoffs from this date onward. This includes i = 0. Rejection ends the project. A target of zero can coexist with actual paths still open.

The thresholds can be computed in advance. The sponsor never needs to know the actual probability of reaching a date. The following sections prove the guarantee and construct a law that caps even a fully informed adaptive sponsor.

---

## Proposition 57 · Removing the grid restriction

The finite-horizon result extends to real probabilities on finite payoff sets. Approximate the marginal probabilities by rationals on the same fixed alphabets. Any law with one set of marginals can be coupled to a law with the other by changing each coordinate with probability equal to that coordinate’s total variation distance. Match common mass first and couple the residuals. The probability of any difference is at most the sum of the distances.

For any policy the expected payoff changes by at most twice the sum of the per-date absolute reward bounds times that probability. The bound survives optimization. There are finitely many threshold calendars, so a subsequence uses the same calendar. Finite probability tables have convergent subsequences. Passing both inequalities to the limit proves the claim. Extend thresholds over omitted zero-probability rewards before taking subsequences.

For infinitely many dates with finite alphabets and summable absolute payoff bounds, truncate and extract a diagonal subsequence of calendars and laws on all finite prefixes. Consistent limiting finite laws define a process. The absolute tail vanishes uniformly, so the guarantees and upper bounds pass to the limit. This gives existence. A large denominator can make the grid algorithm expensive.

## Proposition 58 · A two-date counterexample

True outcomes X and Y have success probabilities 1/2 and 3/4. A funded success pays +1 and a failure −1. Apply weights d and d² with d = 4/5. Before each payment the sponsor sees a high or low report. Each report flips its corresponding true bit with probability 1/4, independently of both true bits and the other error. Neither true outcome is revealed before both decisions finish.

Write q for the probability of two successes. The masses of 00, 01, 10 and 11 are q−1/4, 3/4−q, 1/2−q and q. Thus 1/4 ≤ q ≤ 1/2. The law is chosen without observing the sponsor’s private coin.

**Plan A.** Require a high report on each date. Close at the first low report.

**Plan B.** Always pay on date one. After a low first report, pay on date two regardless of its report. After a high first report, require a high second report.

| Dependence | Expected return of A and B |
|---|---|
| q = 1/4 | 0.32 and 0.36 |
| q = 5/16 | 0.34 and 0.34 |
| q = 1/2 | 0.40 and 0.28 |

Each plan’s return is affine in q. Its value follows by multiplying each true path mass by the two conditional report probabilities and the discounted rewards collected. An equal private mixture of A and B therefore earns 17/50 = 0.34 everywhere.

Why pay after a low first report? When q is small the second success is especially likely following a first failure. Plan B exploits that possibility. Plan A performs better toward the other end. A coin prevents either dependence pattern from exploiting a single fixed choice.

---

## Proposition 59 · Delay with retained benefits

A project costs c now. With probability p it yields a benefit B exactly L years later. Use annual discount factor d between zero and one. Earlier funded benefits are paid even if new funding stops. There are no capacity constraints, setup costs or effects on later opportunities. For a risk-neutral sponsor the expected net in today’s units is

    p B d^L − c.

If a fresh independent project is available every year on identical terms, strict positivity makes continuing every year optimal against every irreversible stopping rule that stops with positive probability. Conditional on the history each omitted project still has that same positive expected net at its start. Summing discounted omitted gains proves the claim. Previously earned rights to payment cancel in the comparison.

**Illustration.** Set p = 0.05, B = 100, c = 1 and d = 0.95. At a delay of 30 years the expected gain is approximately 0.0732 per project. At 31 years it is 0.0195. At 32 years it is approximately −0.0314. The integer cutoff is 31 years. All parameters are illustrative.

The absence of a recognized result during the first thirty years carries no negative evidence when nothing could have matured. Once results can arrive, a missed result might be informative. In this example the success probability is known and projects are independent, so even a matured failure does not predict the next outcome.

**A contrasting model.** Suppose a single unknown type determines all outcomes. A productive program always succeeds at maturity and a barren program never succeeds. Give productivity prior probability 0.05. The first matured failure identifies the barren type with certainty. With no other benefit and positive fees, stopping is then strictly optimal. The one-project forecasts at launch are identical to the independent model.

---

## Proposition 60 · Delayed payouts with several levels

Keep the two-date noisy reports and hidden bits from Section 6. Charge one unit on each funded date. A failed project returns nothing. A successful one earns a payment L periods later equal to either 1/d^L or 3/d^L with equal probabilities. Use independent payout coins. Choose L ≥ 2, so no payment arrives before the choices end, and let pending claims survive closure.

At project start, the three possible net present values are −1, 0 and 2. A successful project has expected net +1 and a failure has net −1. The available reports and decisions are unchanged. Conditional expectation therefore reproduces every policy’s expected score from Section 6. The exact 0.34 versus 0.32 separation survives.

The payments were deliberately scaled to isolate information timing. Holding the future amounts fixed instead makes the expected success return fall with delay. The example shows compatibility of the three complications. It supplies no empirical effect size.
