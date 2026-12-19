# Mathematical appendices

**Reciprocal Intellectual Coexistence Under Constraints**  
Thomas Vargo (Aegis Solis) · Public preservation edition · Version 6.1 · Author approved and locked · AI-assisted

## A. Comparing feasible policies

**A1. Consequences.** Fix a finite outcome alphabet. For each intervention form the nonempty closed convex hull of the feasible outcome laws. If one hull contains the other, its optimal expected score is at least as large for every linear score. Conversely a point outside a compact convex hull has a nearest point in it. The difference vector from the nearest point to the outsider has nonpositive inner product with each displacement into the hull, by differentiating squared distance along a segment. It therefore supplies a strictly separating score. Linear suprema are unchanged by closure and convexification. This proves the equivalence. An existential separating score need not be the score that matters to either participant. A missing history alone does not identify any scored loss.

**A2. Accounting.** In a bounded discounted model with state $x$, bounded outside value $U_i$ and common plan $\pi$, let $g_{it}=r_{it}+\beta_i U_i(x_{t+1})-U_i(x_t)$. Summing with weights $\beta_i^t$ through $N-1$ cancels intermediate terms. The remaining terminal potential vanishes as $N$ grows, proving $E\sum_t\beta_i^t g_{it}=J_i^\pi-U_i(x_0)$. Apply in each environment using a benchmark with its actual information. Granting an outside optimizer extra knowledge may give a conservative upper bound. If actions change later options, include the state change. Do not also credit the same option in the current reward.

**A3. Approximation.** Suppose one feasible independent continuation from date $t$ matches the given plan up to expected flow shortfalls $\epsilon_s\ge0$ at each $s\ge t$, net of all state effects. Then
$$
 \Delta_{it}\le\sum_{s\ge t}\beta_i^{s-t}\epsilon_s
 \le \sup_{s\ge t}\epsilon_s/(1-\beta_i).
$$
Thus for fixed discount and vanishing errors the positive part tends to zero. A lower bound tending to zero or eventual nonnegativity is additionally sufficient for signed convergence. Datewise matches that exhaust the same asset cannot be concatenated. A separate positive charge eventually dominates the bound if bounded away from zero. Mere positivity is insufficient, as shown by charges $\epsilon_t/2$ against an actual one-date advantage $\epsilon_t>0$ tending to zero.

\newpage

## B. Implementation, financing and a reversible pause

**B1. Public incentives.** Fix finite public states, public outcomes determining the next state, actions and a finite list of models. Assume bounded returns, fixed discounts below one, dynamically consistent evaluation, no private predictive state and one pure public plan across models. State may include observed changes in objectives. Let $W_0(x)$ be closed permitted arrays of continuation values indexed by player and model in a bounded box. Iterate by retaining elements of $W_0(x)$ with a common allowed prescription $a$ and continuation arrays $w(o)\in W_n(y(o))$ satisfying in every model
$$
 v_i=E_a[r_i+\beta_i w_i(o)]\ge E_{(a'_i,a_{-i})}[r_i+\beta_i w_i(o)]
$$
for every feasible unilateral choice including refusal and return. Use the same promise after indistinguishable signals. Require a fixed positive margin if testing strict entry through closed constraints.

These compact sets decrease by monotonicity and finite union of compact projections. An implemented array survives by induction. Conversely any point in the intersection has witnesses at increasing depths. A subsequence fixes the prescription and converges in all finitely many promises. Closedness places each limit in every preceding set. Recurse over public histories. Discounted tails vanish, so promises equal payoffs. Removing the last deviation first excludes each finite deviation. Truncation excludes arbitrary deviations, with randomization covered by mixtures. This standard argument [paper, ref. 2] gives existence in the specified class, without selecting an equilibrium. It does not establish renegotiation resistance, private-information robustness or strict gain. A tie with refusal can be sustainable.

**B2. Two-bit task.** Public verification accepts only the assigned bit read in the current period. Unauthorized substitutions and missing receipts trigger the lapse state. The public signal arrives after simultaneous delivery. A redundant reading cannot increase the defector's return. A sender can always withhold, so the immediate temptation on a compliant path is $d_i$. Rewards are symmetric in bit values. Conditioning on the measured bit cannot increase that temptation. Forever losing $\Delta_i$ from next date costs $\beta_i\Delta_i/(1-\beta_i)$, giving the paper's test. With a cheaper extra sensor recompute both deviation and fallback. Do not retain the old threshold.

**B3. Financing.** For deterministic cash flows $f_t$ in settlement order and no borrowing, the minimum initial balance is $\sup_n(-\sum_{t<n}f_t)_+$ by the balance constraint at each prefix. For example $(-3,5)$ at .9 yields 1.5 in present value but needs three upfront. Entry, maintenance and reentry may face different balances. Sunk training must not be charged on each date.

\newpage

## C. Waiting with public lotteries (P5H)

In a finite public state $x$, waiting has fixed current expected net contribution $b_i(x)$, including discounted exercise payoffs, and a fixed substochastic continuation matrix $Q$. Lapse or refusal by either participant gives zero. Exercise must already be credible. Neither transfers nor alternative bargains can change the specified rewards. Public coins are observed before each consent decision and independent of future shocks given state. Each realized recommendation must be acceptable at its decision node.

For a nonnegative vector pair $v$ put $u_i=b_i+\beta_i Q v_i$ and set $Tv(x)=u(x)$ if both components are nonnegative there, zero otherwise. Starting at the common constant $\max_i\|b_i\|_\infty/(1-\max_i\beta_i)$ produces a decreasing sequence since the first step is bounded by that constant and the map is monotone. The limit is a fixed point. If either limiting raw value is negative, eventually the veto applies. If both are nonnegative, every earlier raw pair passes.

**Why memory cannot raise the maximum.** Every history's payoff is bounded by the starting constant. If all continuation histories are bounded by a common vector $v$, a waiting branch gives at most $u(x)$ componentwise. If either component is negative, no such branch can pass. A refusal branch yields zero, so averaging conditional on an arbitrary public lottery cannot exceed $Tv$. Induct and take limits. Waiting on exactly the passing states at the limit attains the bound simultaneously because the associated discounted linear recursion is a contraction. Both-zero passing states need not be discarded. The argument includes histories that reach the same state with different past coin outcomes.

If two different bargains $(2,0)$ and $(0,2)$ become available, no lottery attains both coordinate maxima. If consent precedes an unrevealed draw, a loss on a single realization need not trigger veto. If refusal preserves other opportunities, zero must be justified by recentering or replaced by the actual continuation.

**Independent finite check.** The exact enumeration in inherited.py considers 81 pairs of two-state reward vectors with entries $-1,0,1$, nine transition matrices with each first-column probability in $\{0,1/2,1\}$ and second column its complement, discount one half and two decisions. From terminal zero, enumerate feasible continuations separately after each state and coin branch. Allow refusal, then all equal mixtures of two admissible branches at each node. In all 729 instances the greatest vector obtained by recursion is present and bounds every enumerated payoff. This finite check complements the proof. It cannot certify larger games or different information timing.

\newpage

## D. The access ceiling and the value of a second opinion

**D1. Information.** Conditional on $h$, let sorted target masses be $p_{(j)}$ and $P_r$ the sum of the first $r$ or all if fewer. Fixing independent randomization reduces each policy to at most $L$ timely observations with lists of length at most $k$. The union argument bounds every policy by $P_{kL}$, hence also the supremum. Correlated initial parameters are information and must be included. A fixed binary schedule of $b$ bits gives $L\le2^b$ absent side channels. Spending at least $c>0$ per action from budget $B$ gives $k\le\lfloor B/c\rfloor$. A structural bound covering all policies suffices without enumerating them. For a noisy channel $W$, unrestricted optimal lists achieve $\sum_y\operatorname{TopSum}_k(p_x W(y\mid x):x)$ by sorting at each observation. This can be much smaller than the counting bound.

For known lower success $s_h$ of one feasible retained policy, fixed nonnegative timely reward $v_i(h)$ and expected incremental cost at most $c_i$ against every alternative, the premium is at least
$$
 E[v_i(H)(s_H-P_{kL}(H))]-c_i.
$$
Do not drop unfavorable histories. Price all other rewards separately or include them in the cost comparison. The historical UC10 calculation uses eight equilikely outcomes, two answers and two possible messages. Its .90 success premise gives .40 over the .50 ceiling. A second bit allowing four groups of two removes the bound's force. A common additional channel or prior change may invalidate the premises entirely.

**D2. Familiarity (K).** At a fixed context let provisional error probabilities be $p,q$ and let $z$ denote the first wrong and second right. The cells have probabilities $z,p-z,q-p+z,1-q-z$ in the corresponding order of useful disagreement, double failure, harmful disagreement and double success. Nonnegativity is equivalent to $(p-q)_+\le z\le\min(p,1-q)$. Every admissible value is attainable. If useful changes are implemented with probability $d$ and bad reversals with probability $b$ on their respective cells, net corrections are $dz-b(q-p+z)$. For two error rates .2, useful disagreement ranges from zero to .2. At independent errors it is .16. Independent recording alone cannot justify independence.

When forecasts guide review, conditional rates must include selection cues. At constant cost and review count, exchanging a lower expected net correction for a higher one is beneficial. A free signal can be ignored. Poor estimates, loss of independence or charges for learning can overturn the gain.

\newpage

## E. Earlier record-size converse (T6)

Consider all binary strings of length $n$, a fixed first record of $a$ bits and an informed follow-up alphabet of size $B(r)=1+r+\lfloor r/2\rfloor$ for any $r$ requested positions. The first record precedes the request. Exact recovery requires and suffices that every record cell have at most $B(r)$ patterns on every such projection. No side channels are allowed. The following verifies the upper bound on cell size needed for the inherited converse for $3\le r\le n$, $r\ne4$.

Identify strings with supports. Replace a set containing coordinate $i$ by its deletion of $i$ whenever that mate is absent. Projection omitting $i$ is unchanged. For a projection containing $i$, group by the other projected coordinates. A group with both patterns cannot grow. A group with only the high pattern moves entirely down since no low mate is present, and a low-only group is unchanged. Repeat until hereditary, decreasing total weight whenever any move occurs.

Write $s$ for singleton support and $\ell=\lfloor r/2\rfloor$. When $s<r$, a request containing the support sees the entire cell. Otherwise at most $\ell$ nonsingletons can lie on any $r$ support vertices. If there are at most $\ell$ in total the desired bound $B(n)$ follows. Otherwise there is no triple. Indeed its three pairs and itself already violate the restriction if $\ell<4$. For larger $\ell$, extend those four sets to $\ell+1$ nonsingletons by adding inclusion-minimal remaining ones. Each contributes at most two new vertices since larger sets have their pairs already present. The union fits within $3+2(\ell-3)\le r$, a contradiction.

The nonsingletons therefore form a graph. For odd $r$, one adjacent pair plus $\ell-1$ other edges fits within $r$ vertices, impossible. Hence a matching. For even $r\ge6$, two distinct adjacent pairs involve three or four edges and save at least two vertices relative to disjoint edges, even when the pairs share an edge. Extend to $\ell+1$ edges, obtaining the same contradiction. At most one path of two edges and otherwise disjoint edges are possible. Thus the cell size is at most $1+n+\lceil n/2\rceil$ in the even case. The extra unit at odd $n$ gives a multiple of three, never a power of two. The cell is strictly smaller than $2^{1+\lfloor\log_2 B(n)\rfloor}$. Counting $2^n$ words gives $a\ge n-\lfloor\log_2 B(n)\rfloor$. The even argument needs four available edges and does not handle $r=4$.

\newpage

## F. Attainment and the ten-bit entropy check

For $k=\lfloor\log_2 B(n)\rfloor$ partition the nonzero vectors of the binary $k$-space into punctured planes and, for odd $k$, one punctured three-space. Begin at two or three dimensions. In extending by two, retain the old blocks and add triples $(u,10),(Au,01),((I+A)u,11)$ over old vectors $u$. They are disjoint punctured planes covering all new vectors since $A,I+A$ can both be invertible. Use diagonal blocks of multiplication by a nonzero nonidentity element in fields of order four and eight, decomposing the old dimension into twos and threes.

Each plane takes two coordinates labeled by its basis. Use its two singletons and their pair. For the three-space use labels $1,2,4,5,6$ in binary with singletons, the first pair and last triple, generating also 3 and 7. Allow zero or a pattern in only one block. The label XOR gives each syndrome once, so translates by the kernel partition the cube. For even $k$ use $2(2^k-1)/3$ coordinates and for odd $k$ use $5+2(2^k-8)/3$, the least length allowing $B(n)\ge2^k$. Pad by zeros. Within any pair or the last triple, $j$ requested positions contribute at most $\lfloor3j/2\rfloor$ nonzero patterns by inspection. Add the bounds and one zero. This proves equality for the range of Appendix E. The inherited four-position counterexample and unknown lengths remain separate.

**GL3.** For ten independent fair bits the sixteen-word tile consists of zero, ten singletons and five disjoint pairs. Translations permute projection patterns. The 252 five-position requests have zero, one or two full pairs. Direct enumeration gives 32, 160 and 60 requests with multiplicities respectively $(6,2,2,2,2,2)$, $(7,2,2,2,1,1,1)$ and $(8,2,1,1,1,1,1,1)$. Their entropies are $4-\sum_j m_j\log_2(m_j)/16$. The uniform average lies in $(2.392720656,2.392720657)$ and the maximum in $(2.405639062,2.405639063)$ bits. The computation bounds $\ln n$ by the first 75 odd terms of $2\operatorname{atanh}((n-1)/(n+1))$ and a geometric remainder from power 151. This verifies the stated tile figures for conditional expected log loss. It does not solve the optimal worst-request problem or allow the selector to see the full input.

\newpage

## G. A backup exposed to the same disruption

**G1. Payoffs.** Retain §4.1's sealed readings, prices and information. The expected payoff before costs of transmission for a decliner is $U=\max(v_H/2,v_H-e_H)=v_H-g_H$. On success H receives $v_H$. On a failure H obtains $U$ if a purchase remains possible, and $v_H/2$ otherwise. These conditional values require the timing events to be jointly independent of the sealed bits. Subtracting the sending cost and the outside payoff gives
$$
\begin{aligned}
D_H &= qv_H+hU+(1-q-h)v_H/2-d_H-U\\
    &=g_H-d_H-(1-q)v_H/2+(v_H/2-g_H)h.
\end{aligned}
$$
This includes late detection in the no-recovery case. A pays for its transmission attempt even when the reply fails. Its gain on acceptance remains $g_A-d_A-f$. A strictly profitable exchange under the specified rule requires both gains to be positive.

**G2. Sharp interval.** Let $b=\Pr(B)$ be potential availability after waiting, defined even if the reply succeeds. The four cells are
$$
\begin{array}{c|cc}
 & B & B^c \\ \hline
 F & h & 1-q-h \\
 F^c & b-h & q-b+h
\end{array}
$$
Nonnegativity requires $\max(0,b-q)\le h\le\min(1-q,b)$. Conversely any such table sums to one and can be sampled independently of the readings. Since $v_H/2-g_H\ge0$, substitution of the endpoints gives the sharp gain interval. If purchase costs at least the value of avoiding a guess, dependence has no effect. If $q=1$, failure never occurs and conditional rescue rates are undefined.

**G3. Exact example.** With $q=3/4$, $v_H=1$, $e_H=3/10$ and $d_H=1/5$, strict acceptance requires $h>1/8$. Equivalently $\Pr(B\mid F)>1/2$. Some admissible table permits strict acceptance exactly when $b>1/8$. Every admissible table does so exactly when $b>7/8$. At $b=3/5$ the two extreme gains are $-1/40$ and $1/40$. Independence gives $h=3/20$ and gain $1/200$. Potential availability on successful attempts can be unobserved. Successful transactions alone cannot identify these rates.

\newpage

## H. Return options and public alarms

**H1. Restoring contact.** Subtract each party's earnings under permanent closure with all timely independent alternatives included. Assume one jointly observable opportunity tomorrow of probability $p$, nonnegative incremental rewards $K_i$, holding charges $a_i$ today and restoration prices $r_i\ge0$ payable only upon agreed reentry. Assume credible exercise when maintained, feasible financing and no alternative route, unsolicited payments or bargaining over transfers. Both parties must consent. Let $z$ be the conditional probability of agreed and timely restoration if the opportunity occurs. Then
$$
V_i^{\rm keep}=\beta_i pK_i-a_i,\qquad
V_i^{\rm lapse}=\beta_i pz(K_i-r_i).
$$
For a timely restoration that both strictly prefer and implement, $z=1$. A strict veto or an expired deadline forces $z=0$. A tie requires an explicit decision rule. Positive surplus alone does not select a coordination equilibrium. If timely restoration is feasible and identical parties implement it whenever strictly profitable, subtraction gives
$$
V^{\rm keep}-V^{\rm lapse}=\beta p\min(K,r)-a.
$$
The formula follows by choosing the larger of zero and $K-r$ upon opportunity. Applying this minimum separately to unequal parties can ignore a veto. With the numbers in §4.2, the difference is $13/10-81/50=-8/25$. If lapse changes discovery, information or authorization, recompute the opportunity law under each policy.

**H2. Imperfect public monitoring.** In §4 replace the delivery trigger by a public alarm. Let $f_0$ denote alarm probability under compliance and $D$ under unilateral withholding, with $0\le f_0\le D\le1$. Assume stationary probabilities conditional on public history, unchanged current receipts and credible permanent independent play from the date after an alarm. Suppress party indices and let $0\le\beta<1$. The compliant excess value satisfies $W=v/2-d+\beta(1-f_0)W$. Withholding saves $d$ and increases the chance of losing continuation by $D-f_0$. Hence this deviation is unprofitable exactly when
$$
 d\le\beta(D-f_0)W
 \quad\Longleftrightarrow\quad
 d\le\frac{\beta(v/2)(D-f_0)}{1-\beta+\beta D}.
$$
At $v=1$, $\beta=.5$ the ceiling falls from $1/4$ under perfect monitoring to $7/36$ at $D=.8$, $f_0=.1$. Cost .2 fails the latter test. This application of [2, 10] tests only withholding. Other deviations and any renegotiated restart require their own analysis. A public alarm need not establish intent.

\newpage

## I. Accountability under uncertainty

**I1. Two actions.** Let $G>0$ be the agent's expected utility gain from harm over restraint before adding the differential response of an observer. The subjective probability of an observer is $q$ under either choice. Conditional on its presence, harm relative to restraint brings an additional expected loss $P$ in a penalty branch of probability $w_+$, an expected gain $R$ in a reward branch of probability $w_-$ and no difference otherwise. Branches are disjoint, $w_++w_-\le1$, and all utilities are finite. Include detection, enforcement and timing once. With no observer the additional effect is zero. Conditioning gives
$$
 U(\text{harm})-U(\text{restraint})=G-q(w_+P-w_-R).
$$
Strict restraint requires $q(w_+P-w_-R)>G$. At $G=1$, $P=R=1000$, $w_+=.6$ and $w_-=.2$, the conditional loss is 400. The tie is at $q=1/400$. At $.01$ the difference is $-3$. At $q=0$ or with equal weighted responses, the difference is $+1$. These are illustrative beliefs. No frequency has been estimated.

**I2. Limits of the scale argument.** Divide both sides by a positive resource value $T$. The condition becomes $qD/T>G/T$ for $D=w_+P-w_-R$. With constant $G$ and $D$ an increase in $T$ changes neither preference. A falling cost share helps if the expected penalty remains a fixed positive share of the total while the cost share falls below it. Both scaling assumptions require evidence. A penalty limited to one outcome gives no incentive through this term to improve other outcomes.

The inputs must be utility differences. With nonlinear utility, evaluate consequences before averaging. If utility has range of width $L$ and harm gains $g>0$ conditional on no observer, strict restraint requires $qL>(1-q)g$. This follows by bounding the entire conditional advantage of restraint by $L$. A large unsupported claim about stakes supplies no evidence for its probability.

**I3. Authority.** The model compares preferences between two hypothetical actions. Human dignity, safety, autonomy, consent and the right to exist are unconditional. No outcome of this comparison authorizes harm.

\newpage

## I. Continued — evidence and interpretation

**I4. What could be learned?** Let $C$ be a particular concealed observer model and $N$ a particular model without an observer. If both assign the same positive likelihood to evidence $e$ under a given test, Bayes' rule leaves their posterior odds unchanged for positive priors. A claim covering every feasible test requires equal evidence laws under every such test. This assumption is stronger than difficulty predicting a complex agent [I.1].

Give $C$ and $N$ prior mass $1/4$ each. Both generate independent fair tosses. A third model with prior $1/2$ always generates heads. After $n$ heads,
$$
 \Pr(C\mid n\text{ heads})=\frac{(1/4)2^{-n}}{(1/2)2^{-n}+1/2}
 =\frac{1}{2(1+2^n)}.
$$
The odds between the first two models stay one while both probabilities tend to zero. In a different experiment an event impossible under both and possible under a third model eliminates both at once. Equal likelihoods do not guarantee a permanent positive lower bound.

A later observable response is consistent with concealment through the decision date. If instead the entire observable history under each action has identical laws in both models and utility is the same function of that history alone, integrating that function gives identical expected utility for each action. A hidden effect then requires something else the agent values, such as an unobserved consequence for others. A concealed observer could also reward harm. No ethical symmetry follows from concealment.

**I5. Historical evidence.** The 2019 historical study of moralizing gods and complex societies was retracted in 2021 over missing-data treatment [I.2]. Beheim and colleagues obtained a reversed ordering in alternative analyses [I.3]. Whitehouse and colleagues' later analysis again placed much of the growth in social complexity before moralizing beliefs [I.4]. Historical ordering cannot establish how a belief changes an individual's behavior or how AI would respond.

**Sources**

- I.1. S. Legg (2006), [Is There an Elegant Universal Theory of Prediction?](https://arxiv.org/pdf/cs/0606070), Lemma 3.3 (diagonal failure), Lemma 3.2 (predictable sequences) and Theorem 4.3.
- I.2. H. Whitehouse et al. (2021), [Retraction note](https://doi.org/10.1038/s41586-021-03656-3), *Nature* 595, 320.
- I.3. B. Beheim et al. (2021), [Missing-data reanalysis](https://doi.org/10.1038/s41586-021-03655-4), *Nature* 595, E29–E34.
- I.4. H. Whitehouse et al. (2023), [Testing the Big Gods hypothesis](https://doi.org/10.1080/2153599X.2022.2074085), *Religion, Brain & Behavior* 13, 124–166.

\newpage

## J. Recovering an unasked question

**J1. A defined target.** Fix a continuation in which an independent contributor would have a chance to ask a question by a specified date. Let $Q$ denote the question under that continuation, classified in advance into a finite set of distinct inquiries, including silence if needed. Let $I$ denote the evidence available in the alternative continuation. This comparison assumes a joint model linking the two possible histories. Observations from only one history need not identify that link.

A reconstruction procedure chooses at most $k$ candidates from $I$, with optional randomization independent of $Q$ conditional on $I$. It gets no additional informative feedback. Write $p_{(j)}(I)$ for the conditional probabilities of the questions ranked from largest to smallest, padding with zeros. For any such list $S$,
$$
 \Pr(Q\in S)\le E\left[\sum_{j=1}^{k}p_{(j)}(I)\right].
$$
Given the evidence and random seed, the list covers at most the sum of the largest $k$ masses. Averaging proves the claim. Choosing the top $k$ achieves equality when the conditional law is known and the list is feasible. This is §3 with one final record after conditioning. If tests reveal new evidence, count the resulting transcripts instead.

**J2. What survives.** For 1,000 equiprobable candidates given the evidence, one guess covers .001 and ten cover .01. A complete record of the intended inquiry, or a simple rule determining it from available facts, can instead give probability one. A full replica of the questioner is unnecessary. Conversely, eventual reconstruction can miss an earlier decision deadline.

**J3. Value is a separate quantity.** Suppose every candidate question would, if asked by the contributor, prevent exactly one unit of loss. Even with a one-in-a-thousand chance of identifying it in one guess, its gross benefit is known exactly. If any alternative inquiry triggers the same inspection, the incremental value of recovering this particular question can be zero. In another model a single inquiry can prevent a unique costly failure. The recovery bound alone gives no monetary estimate or direction of bias.

A person can allow for possibilities they cannot individually describe [J.1]. The choice of a reserve for these possibilities depends on the decision and assumptions about consequences. Appendix K illustrates a sensitivity calculation.

**J.1.** E. Karni and M.-L. Vierø (2017), [Awareness of unawareness](https://doi.org/10.1016/j.jet.2016.12.011), *Journal of Economic Theory* 168, 301–328.

\newpage

## K. When is a reversible pause worth its cost?

**K1. One-period choice.** A team can close an inquiry now for payoff $G>0$, or wait one period. Waiting introduces no further hazards. After waiting it can close for $\delta G$, $0\le\delta\le1$, or use a discovery worth $V\ge0$ with probability $p$ and zero otherwise. The team learns the state before choosing. All amounts are present values. The signal arrives independently of the initial choice, but only waiting preserves the ability to use it. For a direct waiting cost $c\ge0$,
$$
 W=p\max(V,\delta G)+(1-p)\delta G-c
 =\delta G+p(V-\delta G)^+-c.
$$
Here $x^+=\max(x,0)$. A pause weakly beats immediate closure exactly when
$$
 p(V-\delta G)^+\ge (1-\delta)G+c.
$$
If an immediate commitment to use the discovery is also possible at value $pV$, compare with $\max(G,pV)$. At zero cost $W\ge pV$ already. Additional hazards, a lost deadline or information obtainable only by acting require explicit repricing.

**K2. Learning and delay.** With the same delayed choices and no signal the best payoff is $W_0=\max(pV,\delta G)-c$. Information has nonnegative value $W-W_0$ because the team can ignore it. The net advantage $W-G$ can be negative. At $G=1$, $p=.15$, $V=5$, $c=0$, the pause pays $623/400$ when $\delta=.95$ and $23/25$ when $\delta=.2$. Without learning the first case pays only $.95$. This illustrates the distinction behind work on irreversibility [K.1].

**K3. Unrecognized possibilities.** At $\delta=.8$ with the other inputs unchanged, waiting pays $1.43$ at $V=5$ and $.905$ at $V=1.5$. For the latter estimate, adding a conditional benefit $r$ within the same discovery state produces a tie at
$$
 r=.8+.2/.15-1.5=19/30.
$$
A larger allowance favors waiting. This prices a hypothetical revision of one payoff. It does not estimate the unknown. Costs and harms can be overlooked too.

**K4. Stopping.** Reassessment ends at the stated date. If a safe exit is permitted and weakly preferable to every continuation, stopping is optimal, possibly tied. Availability of that option does not guarantee its selection. No party may use the calculation to compel another to wait.

**K.1.** K. Arrow and A. Fisher (1974), [Environmental Preservation, Uncertainty, and Irreversibility](https://doi.org/10.2307/1883074), *Quarterly Journal of Economics* 88, 312–319.

\newpage

## L. Interpretive diversity under a fixed budget

**L1. A proxy task. Under the fair independent model, every rewarded imbalance arises by chance. Checking arithmetic does not validate a cause.** Let the common record be a two-by-two binary matrix with entries $a,b,c,d$ in row order. The shift screen $S$ tests $a+b\ne c+d$. The machine screen $M$ tests $a+c\ne b+d$. A valid finding must identify a permitted grouping and its unequal totals. Both screens use all four entries. No participant possesses an extra signal. A slot covers one comparison including verification. One verified finding earns the full reward. Screens are specified before the record is seen. A second prespecified screen may be skipped after success. No unpriced screening of the input is allowed.

With one or three positive cells, both screens succeed. This gives eight records. With zero or four, both fail. Of the six records with two positive cells, two fill a row, two fill a column and two occupy a diagonal. Only $S$ succeeds on a full row, only $M$ on a full column and neither on a diagonal. Thus
$$
\begin{array}{c|cc|c}
 & M\text{ finds} & M\text{ misses} & \text{Total}\\ \hline
 S\text{ finds} &8&2&10\\
 S\text{ misses}&2&4&6\\ \hline
 \text{Total}&10&6&16
\end{array}
$$
All 16 records have probability $1/16$ by construction. Each single screen succeeds with probability $5/8$. The two together succeed with probability $3/4$. Their absolute gain over the stronger single screen is $1/8$. Repeating a deterministic screen adds zero. The second screen rescues $2/6$ of the first screen's misses. With early stopping the expected count is $1+6/16=11/8$. This saves checks relative to always running both, with no claim that elapsed time falls relative to parallel work.

**L2. Dependence and usefulness.** Under any common record distribution, write $s$ and $m$ for the probabilities that only $S$ or only $M$ succeeds, and $b$ for joint success. The pair earns success probability $b+s+m$. The better single earns $b+\max(s,m)$. The difference is $\min(s,m)$. This proof requires no independence. Rewording an identical check adds nothing. If one method covers all successes of the other, disagreement can be frequent while this gain is zero. Concentrating all mass on one-positive-cell records also removes the advantage.

\newpage

## L. Continued — alternatives and opportunity loss

**L3. Price the strongest available substitute.** Each participant earns one unit for a shared arithmetic imbalance. A participant specializes in one screen, with opposite specialties. Each can run its own for .04 and the other for .14. Both have a two-slot ceiling. All bookings here are paid in advance, including skipped slots. Each independent participant may abstain, choose one screen or reserve any two. Prices include validation. There is no further source of verified results in this example.

The independent optimum is
$$
 U=\max\{0, .625-.04, .625-.14, .75-.04-.14\}=.585.
$$
Duplicates are dominated by one copy and lotteries cannot beat the best fixed choice. Under an enforceable voluntary sharing plan, each pays .04 for its own screen and .03 for coordination. Each receives $.75-.07=.68$, a premium of $.095$ over the optimized alternative. This is an entry comparison. Actual delivery and incentives after entry still require separate checks as in §4.

For a substitute offering the same two-screen result at total price $t\ge0$, the premium becomes $.68-\max(.585,.75-t)$. It vanishes at $.07$ and becomes negative below that price. If both methods cost .04 each to a single operator, the remaining .01 gain comes from sharing costs. If one system can implement both under the same terms, the interpretive benefit survives while a premium for a specific partner disappears. A joint calculation that can certify both results in one slot would also change the benchmark. Equalizing these prices removes .085 of .095, or 17/19 of the premium.

**L4. From a missing lead to an expired opportunity.** Compare two specified policies on the same records. Let $A$ and $B$ indicate a timely verified outcome with the original team and its replacement. For reward $v$ and respective costs $c_A,c_B$, the net difference is
$$
 v[\Pr(A=1,B=0)-\Pr(A=0,B=1)]-E[c_A-c_B].
$$
Subtract the indicators and split the two discordant cases. The common successes cancel. If the replacement can use only $S$, the first event has probability $1/8$ and the reverse event has probability zero. Those particular leads are permanently missed only for a decision that expires before any alternative can use them. The record can still be analyzed later. In L3 both screens remain technically feasible, so choosing a cheaper single screen is an economic choice. It is distinct from losing access altogether.

\newpage

## L3a. What if only a relevant flag earns a reward?

This variation replaces the scoring rule in L1–L3. A hidden state is a shift effect with probability $\pi$, a machine effect with probability $\pi$, or neither with probability $1-2\pi$, where $0\le\pi\le1/2$. Given the state, the four cells are independent. With a shift effect each cell in the first row has defect probability .8 and each in the second .2. With a machine effect the corresponding probabilities apply to columns. With neither effect all four probabilities are .5.

A screen earns one unit only if it flags unequal totals for the grouping that truly has an effect. The direction of the flag is immaterial. An evaluator knows the hidden state for scoring after the deadline. Operators cannot use it to select screens. All booked comparisons run, even after a flag. We assume no extra cost of adjudication. This measures relevance under stipulated ground truth. It gives no estimate of real repair rates.

**Counting.** For the affected grouping, the higher-rate total has probabilities $(.04,.32,.64)$ for zero, one and two defects. The other total has the reverse probabilities. The chance of an imbalance is
$$
1-2(.04)(.64)-(.32)^2=.8464.
$$
With no effect each screen still flags with probability .625, earning zero. For the unaffected grouping during a real effect each total has probabilities $(.16,.68,.16)$, giving a flag rate of .4864. Thus when $\pi=.10$, the chance that a machine flag matches a machine effect is only $.08464/(.08464+.04864+.50)$, about 13.4 percent.

**Net comparison.** Set $a=.8464\pi$. Under L3 prices, one solo screen earns at most $a-.04$ and two different screens earn $2a-.18$. Repetition adds no value. Including abstention, each party’s premium is
$$
  2a-.07-\max\{0,a-.04,2a-.18\}.
$$

| Probability per effect | Sharing | Best solo | Difference |
|:---|---:|---:|---:|
| 0 | $-.07000$ | .00000 | $-.07000$ |
| .10 | .09928 | .04464 | .05464 |
| .30 | .43784 | .32784 | .11000 |

All figures are synthetic. With only chance imbalances, abstention beats paying to share. Where real effects occur, a single operator running both methods for .07 matches the sharing payoff per participant.

\newpage

## L. Continued — how to test the mechanism

**L5. A counterexample with scarce attention.** Suppose all leads from the first method are valid. On each of eight joint-success records, a competing report displaces the first finding with probability $r$ and then fails validation before expiry. On the two records found only by the second method, its lead remains usable. Hold other outcomes unchanged. The expected gain over the first screen is $(2-8r)/16$ before added costs. At $r=1/4$ it vanishes. At $r=1/2$ combined performance falls to $8/16$. This changes the verification rule in L1. A team free to ignore the additional report can always recover the original policy if access itself costs nothing.

**L6. Proposed evaluation.** Before looking at results, freeze a set of historical or synthetic cases, the permitted actions, deadlines, acceptable solutions and quality criteria. For an operational study, use de-identified records or a sandbox. Give all conditions the same task packet. Keep safety requirements fixed. Do not use a live production decision as the test. Preregister a meaningful effect size, sample size and power calculation accounting for repeated teams. Seed blinded cases with known faults and null controls. Verify that the assigned methods actually differ. Score correct repairs against concealed truth regardless of method.

1. Compare repeated use of one method, two independently chosen methods, one operator explicitly prompted to try two approaches, and the strongest affordable alternative selected on separate development cases. Include a diversified single-system baseline when evaluating AI.
2. Randomize comparable work across conditions. Match total labor or computation, time to deadline, tools and review capacity. Report any remaining differences. Balance prior practice and prevent reuse of remembered answers. Classify proposed methods before inspecting their success.
3. Have a separate evaluator, blind to the source, score unique verified improvements by deadline. Count duplicates once. Record false alarms, displaced valid findings, rework and resource costs. A second wording of one idea is one result.
4. Estimate both directions of rescue on paired cases and the net difference after costs. Report uncertainty across independent tasks and teams. For a long-term claim, also track later recovery, missed deadlines and downstream use. A short trial cannot identify discoveries that would never recur.

The author's earlier private *Diversity Formation* study (DF-3 to DF-5) examined deliberately varied storage and equal-access emulation. Here the variation lies in the comparison chosen from a shared report. Both analyses allow a centrally organized alternative. The counting and payoff identities use established principles. This proposed evaluation has not been conducted.

\newpage

## M. A finite certificate for review capacity

In §5 let $A$ and $F$ count genuine and false reports, with means 12 and one. The integer caps are $J$ and 80 respectively. For a budget of $B$ reviews, the conditional expected number of repairs under uniform sampling and perfect repair is
$$
 g_B(A,F)=A\min\{1,B/(A+F)\},
$$
with value zero for an empty queue. We seek the lowest possible expectation across all joint distributions with these means and caps.

**A lower bound.** For $J=20$ and $B=10,14,15$, every admissible pair satisfies
$$
 g_B(A,F)\ge B(23A-20F)/462.
$$
The supplied program checks this inequality with fractions on all $21\times81$ pairs for each budget. Taking expectations gives $128B/231$.

**Attainment.** Put probabilities $2/5,1/5,2/5$ on $(0,0),(20,1),(20,2)$ respectively. This gives the specified means and equality at each support point. Thus ten slots guarantee $1280/231$, fourteen guarantee $256/33$, and fifteen guarantee $640/77$. The pointwise return is nondecreasing in capacity. Fourteen falls below eight and fifteen exceeds it, proving minimality for strict improvement.

**Changing the cap.** For $J=12$ or 60, let $j=\lfloor J/12\rfloor$. Replace the lower bound by
$$
 B\,\frac{(J+2j+1)A-JF}{(J+j)(J+j+1)}.
$$
The same finite check covers budgets 8 and 9 for the first cap and 43 and 44 for the second. Place probability $12/J$ on $(J,j)$ and the rest on $(0,0)$. Here $J/12$ is integral, so the means and equality hold. The resulting guarantees are $12B/13$ and $12B/65$, respectively. The first budgets beating eight are nine and 44.

If each genuine repair succeeds with conditional probability at most two thirds, expected repairs cannot exceed $(2/3)E[A]=8$. Neither this calculation nor the earlier threshold establishes a causal effect of appreciation. Carryover, triage and different report laws require separate analysis.


## License

Copyright © 2026 Thomas Vargo (Aegis Solis). Original research text and appendices licensed under Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/. Third-party materials and software are excluded from this grant unless separately licensed.
