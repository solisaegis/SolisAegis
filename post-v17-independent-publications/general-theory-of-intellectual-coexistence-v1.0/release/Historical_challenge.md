**Historical challenges; corrections in Mathematical_review.md and Originality_and_readiness.md govern items 8, 12 and 17.**

# Counterexamples, adverse findings and unsuccessful methods

All examples are exact unless marked otherwise. "Replay" names the section of `code/review_checks.py` that rechecks each one.

## A. Counterexamples and adverse findings

| # | Target | Exact construction | Consequence | Replay |
|---|---|---|---|---|
| 1 | Quantifier order in Section I | A reveals the world in its record. B has two policies that output "1" and "2" and does not observe the world. | Worldwise rival response gives gap 0. One committed mixture gives $G=1/2$ (uniform prior, 0–1 loss). The edition's $\min_q$ before $\max_w$ is essential. | I |
| 2 | "Minimax error determines capacity" | $r=1/4$, $\beta=4/5$: binary signals give $\rho=1/4$ and $\rho=2/3$. | Already in the edition (sharp envelope). Confirmed. | B |
| 3 | "$r$ and $L$ determine capacity" | Binary $P=(\tfrac45,\tfrac15)$, $Q=(\tfrac25,\tfrac35)$ versus ternary $P=(\tfrac45,\tfrac15,0)$, $Q=(\tfrac25,\tfrac3{10},\tfrac3{10})$. | Same $r=1/3$ and $L=3/5$, but $\rho=2/9$ versus $3/10$ at $k=4$. A weaker invariant fails. | F |
| 4 | "Pairwise detectability determines the common gap" | $P=(\tfrac12,\tfrac12)$ with $\{(1,0),(0,1)\}$ versus $\{(1,0),(1,0)\}$. | Pairwise-equivalent dichotomies, common gaps 0 and 1/2. | F |
| 5 | Uniformity of SC-1 in β | Full-support $P$; any fixed design. | $\rho\to0$ as $\beta\to1$ (T4). The audit complexity $\log(1/\varepsilon)/C_*$ is not uniform in β. | C, D |
| 6 | Equal exponents when patience grows with $n$ | Bernoulli $1/4$ vs $3/4$, $k_n=\lfloor e^{n\kappa}\rfloor$. | For $\kappa>D(Q\Vert P)=0.549$, $\rho_n\to0$ although $r_n\to0$ exponentially (T5). | D |
| 7 | "Heterogeneous rate is the global Chernoff rate" | Section E scenarios A and B. | Rates are 0.1308 and 0.2728, against global Chernoff rates of 0.035 and 0.112 (T6). | E |
| 8 | Convex joint formulation for heterogeneous discounts | T8(a) data. | Disconnected feasible transfer set, so no convex lift exists. | P |
| 9 | Interchanging "some $w$" with the certificate weights (SC-2) | $P=(\tfrac12,\tfrac12)$, $Q_1=(1,0)$, $Q_2=(0,1)$, $\beta=4/5$, $g=1$, $w_1+w_2=3$. | Every mixture weight is passed by some endpoint allocation, but no allocation is feasible. The edition's warning is confirmed with an explicit instance. | H |
| 10 | Unilateral incentives imply robustness to groups | Cross-check alarm: $f_0=1/20$; a unilateral deviation is always flagged; an identical joint deviation is never flagged; $\beta=4/5$, $w=1$, gain 1. | Unilateral reserve $6/19\le1$, yet the joint deviation is profitable for both. Not coalition-proof. | L |
| 11 | Enforced versus self-enforced settlement | $\beta=1/5$, $f=1/20$, $d=11/20$, $g=1/10$, $s=(3,0)$. | Enforced transfers are feasible on $[81/100,219/100]$. A payer who pays after acting can be induced to pay at most $489/1000$, so the self-enforced version is infeasible. The edition's network example is unaffected (slack $13/3$). | L |
| 12 | Renegotiation | Any SCE-1 instance with all $S_i>0$. | The absorbing fallback is Pareto-dominated, so the profile is not weakly renegotiation-proof (T10). | L |
| 13 | State-by-state stationary tests (SC-4) | State H (flow 1) moves to L (flow 0) with probability 1/2; perfect monitoring; $\beta=4/5$. | A static test allows gain up to 4; the true capacity is 4/3. A gain of 2 passes the static test and is not an equilibrium. | M |
| 14 | On-path data identify obedience (self-confirming beliefs) | True detection gap 0; believed detection 1; $\beta=4/5$, $f=1/20$, $w=1$, gain 1. | Under the belief the gain is deterred (believed capacity $19/6$). Under the truth it is not. On-path data never correct the belief. | M |
| 15 | Interim versus ex-post obedience | Gain $+2$ or $-4$, equally likely, depending on another player's private type. | Interim mean $-1$ (obey); ex post fails for $+2$. Revealing the type publicly destroys obedience. | M |
| 16 | Inquiry is inexhaustible | FL-6 example; URC touching classes. | Value stops after 4 attempts; infinite inquiry can be worthless (interpretive layer §2). | N |
| 17 | More evidence always helps (finite) | FL-2 midpoint; SC-1 finite warning (edition). | Confirmed. The value of information is non-monotone in the number of draws. | D |
| 18 | Disregarded knowledge is visible in Section I | Supplement S.3. | Section I measures optimized capability. Disregard needs a separate use-regret term. | Q |

## B. Unsuccessful methods and dead ends (preserved)

1. **Random search for heterogeneous-discount nonconvexity.** About 4,000 random 3-letter instances were tried with float LPs on 161-point grids and stopped after roughly 6 minutes with no recorded find. A structured construction then succeeded: a patient participant needing a decisive rare flag, and an impatient one needing power. Lesson: the phenomenon needs *opposed* tangent points on the testing region; generic random laws rarely produce it.
2. **Single linear-fractional families.** Any one-parameter family with a single fractional letter gives a convex reserve curve (a hyperbola). Nonconvexity needs at least two incompatible preferred tests.
3. **Common deviation law with heterogeneous discounts.** We expected nonconvexity and found the opposite: the reserves are linear after gap normalization (T8c).
4. **Exact asymptotic constant for $1-\rho_n$.** Lattice effects in the Bernoulli example make $(1-\rho_n(k_1))/(1-\rho_n(k_2))$ drift around $((1+k_1)/(1+k_2))^{t^*}$: 1.936 → 2.018 versus 1.956 for $n=80$…640. Only the two-sided bound T5 is claimed, not a sharp constant.
5. **First versions of the replay.** A first version of the synthetic Supplement example had no lead-time shortfall. Immediate correction was then always optimal and the adviser's signal worthless, so the assertion failed. It was redesigned. This is preserved as a reminder that the supplement's conclusions are parameter-dependent (S.10 item 5).
6. **Convergence speed for T6.** The heterogeneous rate converges at the second-order (Strassen) speed. Incremental rates at $n\approx10^3$ still exceed $D$ by about 0.004. The rate claim rests on the proof; the numbers are consistency evidence only.

## C. Items not reopened (honest scope)

These inherited items were **not** independently re-proved analytically in this review:
- CDS stopped synchronization and hybrid scheduling;
- coupled reversal tails;
- v2.1 critical/adaptive pricing (GT21-EA);
- CTC scoring and continuation;
- PCF mixtures in full generality.

Their recorded dispositions stand, and the predecessor verifier's numerical checks pass. UC-6 and URC-2 were read and their arguments checked without finding a gap. FL-6 was independently re-derived by Bayes dynamic programming (840 exact comparisons), and FL-1/UC-4 bounds were checked for composite classes (200 exact cases). No historical container is missing for the items examined; the original source editions of the Archive and Coexilia are missing (see the interpretive layer).
