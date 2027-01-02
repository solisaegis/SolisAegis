# When helpful conduct outlasts its motive
## Paid self-revision, information costs and the limits of foresight
Aegis Solis   /   Independent research preprint   /   v1.0   /   1 January 2027
> An agent may accept a payment to care less about helping because the reduction changes nothing it does today. Which future conditions would reveal the difference? Who decides whether to take that risk?
## Abstract
We study successive decision makers who can exchange a reduction in the weight on a recipient’s success for a private gain. Each evaluates the future using its own weight and anticipates later choices. We establish three conditional results for this finite ladder of weights.
First, with only adjacent downward moves and gains that do not increase as concern falls, planning over a finite horizon retains at least as much weight at every date as choosing one period at a time. Raising the discount factor within the planning model can nevertheless lower retention.
Second, in a periodic environment, sufficiently patient planners drop through levels whose removal costs them no task value. We give an explicit sufficient discount bound. A tie can change the recipient’s success probability even when the original evaluator loses no value.
Third, when upward moves are allowed, a bound on later rewards for undoing each increase excludes a strict incentive to increase. The proof accounts for the freedom of future evaluators to revise again.
## Scope and status
This is a mathematical model of stipulated preferences. It does not establish how an AI acquires concern or whether a real system would trade it away. We make no priority claim for hidden erosion, which has a close experimental precedent [1]. The narrower results below are candidates for specialist review.
This standalone companion to The Architecture of Peace asks how a change in incentives can affect future cooperation. The proofs stand on the assumptions stated here.
Substantial AI assistance. No peer review or qualified independent human verification. Originality remains unconfirmed.
© 2027 Aegis Solis · CC BY-ND 4.0 · https://creativecommons.org/licenses/by-nd/4.0/
---
# 1   Model and timing
## What changes, and who decides
Dates are discrete. Concern is a weight in the finite set {0, η, 2η, …, Nη}, where η > 0. A higher weight values the recipient’s success more. At date t an evaluator with weight w may keep it or, when w > 0, lower it one step and collect gₜ(w) ≥ 0. Theorem 3 separately permits increases. Revision precedes the task. With no upward option, zero is absorbing.
The revised weight chooses a task policy from an exogenous finite menu of pairs (H,C). Here H is expected success and C is expected cost. At weight x the score is xH − C. Write Hₜ(x), Cₜ(x) for the chosen outcome and vₜ(x) for the maximum score. Use a fixed, public tie rule for each date and weight. Unless stated otherwise, skipping precedes unconditional action, followed by checking. A revision tie favors staying. Dates and current weights determine continuation choices. No hidden state depends on past revisions.
## Foresight
The current evaluator scores all later tasks at its own weight w, includes each revision payment once and discounts by δ per period. Its successors optimize at their own weights. A planner uses backward induction on a finite horizon. A one-period chooser optimizes the current stage alone. We compare the resulting streams using the same discount. For the periodic case we specify the infinite-horizon solution in Section 5.
## Information example
Skipping is free. Acting costs 1 and helps with probability p. A signal costs k and is correct with probability q conditional on either outcome. There is no payment for success. Define m = pq + (1 − p)(1 − q). A positive signal has probability m. Without a signal the best score is B = max(0, wp − 1). Buying permits separate choices on each signal branch, giving
> V = max(0, wpq − m) + max(0, wp(1 − q) − (1 − m)) − k.
Each maximum chooses the better probability-weighted contribution. Checking wins strictly if V > B. At w = 0 no positive price is justified with free exit. A compulsory expense avoidable through checking would change this conclusion.
---
# 2   The cost of handing over control
## A useful identity
Suppress the date. Let X(u,x) = uH(x) − C(x), the value to u when x controls the task. The loss from handing control to x is
> (1)   ℓ(u,x) = v(u) − X(u,x) = v(u) − v(x) − H(x)(u − x) ≥ 0.
The equality follows by substitution. Nonnegativity follows from optimality. This is generalized Bregman regret using the selected subgradient H(x) of the convex upper envelope v [5]. At a kink the selection matters.
Adding the two optimality inequalities at different weights gives (a − b)[H(a) − H(b)] ≥ 0. In particular, when u ≥ a ≥ b,
> (2)   X(u,a) − X(u,b) = ℓ(a,b) + (u − a)[H(a) − H(b)] ≥ 0.
Expanding the loss also gives
> (3)   ℓ(u,b) = ℓ(u,a) + ℓ(a,b) + (u − a)[H(a) − H(b)].
Thus a direct change can cost the first evaluator more than the sum of losses charged by successive evaluators. Each one-period evaluator lowers its weight exactly when its payment exceeds its own immediate loss.
## Fixed prices and small steps
For 0 ≤ H ≤ p, adding both directions of the loss bounds a single downward loss by η[H(w) − H(w−η)] ≤ ηp. A fixed payment g > ηp therefore drives one-period choice to zero on any finite ladder with step η, whatever the signal prices. This assumes the same lump payment per step. Reducing η increases the number of payments. A fixed total budget or a payment proportional to η needs separate analysis.
At p = 0.40, q = 0.90 and k = 0.10, the best value is the maximum of 0, 0.40w − 1 and 0.36w − 0.52. Weight 2 loses 0.20 by dropping to 1. If arbitrary successive offers are permitted, 3 can move to 1.45 at zero loss and then to 0 at loss 0.002. A gain of 0.01 for each move makes each offer attractive. This example changes the menu.
---
# 3   Theorem 1 · Planning versus one step
## Finite horizon ordering
At each date suppose gₜ(w) is nondecreasing in w on the positive ladder. Use the downward menu in Section 1 and a common δ in [0,1]. At any state where the one-period chooser keeps, the planner keeps. Starting together, the planner’s weight is at least as high after every revision. Its discounted stream is worth at least as much to every evaluator at or above the initial weight.
## Proof
Let Uₜ(s,u) be the planner’s stream value to u upon entry at s. Put all terminal continuation values at zero. First prove Uₜ(s,u) ≥ Uₜ(s−η,u) for u ≥ s > 0 by backward induction. At t write A(x,u) = Xₜ(u,x) + δUₜ₊₁(x,u). For fixed u, A is nondecreasing through all x ≤ u by (2) and the induction hypothesis.
For two distinct starting levels, paths under the same rule cannot cross because a change is at most one step down and paths coalesce at equality. Thus discounted successes starting higher are weakly greater. A comparison of two such streams favoring the higher path at evaluator s still favors it at u ≥ s, since the score difference has nonnegative slope in u. This also applies to the two first moves followed by planner continuation.
Write b = s−η. If the lower entry keeps, the upper entry either keeps with A(s,u) ≥ A(b,u), or drops to b and receives a nonnegative gain. If the lower entry drops, dropping from s gives A(b,u) + gₜ(s) ≥ A(b−η,u) + gₜ(b). Should s instead keep, its preference over dropping extends to u by the slope argument. These cases prove the induction, including b = 0.
At evaluator w, planning adds δ[Uₜ₊₁(w,w) − Uₜ₊₁(w−η,w)] ≥ 0 to the immediate advantage of keeping. This proves the first assertion. Paths can first reverse order only by separating from equality in the wrong direction, which the first assertion excludes.
Finally compare streams from the same state by backward induction. The planner weakly prefers its move to the short chooser’s move followed by planning. This holds for u ≥ w by the slope argument when the moves differ. Replacing that planning continuation by one-period decisions cannot improve its value to u by induction. This proves the last assertion.
---
# 4   What the ordering does not imply
## An adverse payment schedule
Take η = 1, p = 0.40, q = 0.90, two prices 0.10 and 0.40, and start at 2. Only a final drop from 1 to 0 pays, with gain 1. A one-period chooser stays at 2 twice. At δ = 1 a planner gives up 0.20 today to collect 1 tomorrow and follows 1 → 0. The reward for dropping increases as concern falls, violating Theorem 1.
## Three dates with a common payment
Set η = 1. Start at 3, take prices L,R,L with 0 ≤ L < 0.30 < R < 0.46, and define a = 0.66 − L, b = 0.66 − R and c = 0.30 − L. Let 0 < g < min(b,c). At L, weights 3 and 2 check. At R, weight 3 checks and 2 skips. Weights 1 and 0 skip throughout. The one-period path is 2 → 1 → 0. Only the first reduction occurs while helping continues. The second removes the willingness to resume at L.
On the last date 3 drops to 2 and 2 stays. In the middle, 3 stays because b + gδ > g. Weight 2 keeps exactly when cδ ≥ g(1 + δ), or δ ≥ d = g/(c − g). At the first date keeping scores a + bδ + (a + g)δ². Dropping scores a + g + gδ + gδ² below d and a + g + aδ² otherwise. Subtracting gives the first-date keep condition
> Below d, require aδ² + (b − g)δ − g ≥ 0. At or above d, require gδ² + bδ − g ≥ 0.
For L = 0.10, R = 0.40 and g = 0.01, the switch is at (√849 − 25)/112 ≈ 0.036943. The one-period and fully patient paths score 0.59 and 1.39 under weight 3 without discounting. The terminal planner still lowers concern.
## Greater patience can reverse the first decision
At L = 0.01, R = 0.45 and g = 0.05, the paths at δ = 0.20, 0.215 and 0.25 are respectively (3, 3, 2), (2, 2, 2) and (3, 3, 2). Each entry gives the weight after that date’s revision. The middle self now keeps weight 2 above the boundary 5/24, reducing the cost of handing over. Theorem 1 compares each planner to a one-period chooser. It does not order two planners by patience.
---
# 5   Theorem 2 · The patient limit
## Periodic environments
Assume the task menus and tie choices repeat every D dates. Use the finite downward ladder and a constant gain g > 0. Take 0 < δ < 1. At every date and weight use a sequentially optimal decision, anticipating the same rule later. Require bounded continuation values. Let L(w,s) sum ℓₜ(w,s) over one full cycle.
Mark zero stable. Process weights in increasing order. At w let s be the largest already stable weight below w. Mark w stable if L(w,s) > 0. For sufficiently large δ below one, every stable weight stays forever, and every other weight drops at once. From starting w the limiting weight is the largest stable level at or below w, with zero task loss to w in every phase.
## A computable sufficient bound
Let λ be the smallest positive L(w,s) encountered by that recursion. If none occurs, no bound beyond 0 < δ < 1 is required. Otherwise it suffices that
> δ^(N+D−1) λ > Ng(1 − δ^D).
## Proof
Induct up the ladder. Zero stays. By induction all intermediate weights below w down to s drop immediately until s is reached. At w the same evaluator decides on every date until its first drop. Relative to staying forever, it can compare dropping now with any finite wait or never dropping. This is ordinary discounted stopping at that level. Repeated substitution of the one-step maximum justifies the comparison since the bounded discounted remainder tends to zero.
If L(w,s) = 0, every phase loss is zero since none is negative. Identity (3) puts every intermediate loss at zero as well. Dropping now gives a positive sequence of gains as early as possible. Any delay strictly reduces its value.
Otherwise any immediate drop reaches s within N decisions and collects at most Ng in discounted payments. Starting N dates from now, every block of D dates loses at least λ before discounting. Discounting each block at its last date bounds total loss below by δ^(N+D−1)λ/(1 − δ^D). Earlier losses are nonnegative. The displayed inequality makes dropping strictly worse in every phase, even after a wait. This proves the induction. The bound is sufficient and can be conservative.
---
# 6   A score can hide a change in conduct
## A correction to the interpretation of Theorem 2
The limit preserves the task score assigned by the original evaluator in anticipated phases. A tie can leave the score unchanged while changing both the expense and the recipient’s probability of success.
Use weights 0, 1, 2 and 3. Take a constant environment with p = 0.50, q = 0.80 and k = 0.20. Use the stated priority of unconditional action over checking when tied. The signal is positive half the time. Checking and acting only on positives succeeds with probability 0.40 at expected cost 0.70. Acting unconditionally succeeds with probability 0.50 at cost 1.
> Weight 3 assigns each policy a score of 0.50. Weight 2 assigns checking 0.10 and unconditional action zero. Weight 1 skips.
The stable levels are 0 and 2. For sufficiently patient planning from 3 the immediate reduction to 2 preserves the original task score but cuts the success rate from 50% to 40%. This is a ten percentage point loss. The revision gain is separate from the task score.
## What can be guaranteed
If each anticipated phase has a unique optimal outcome pair (H,C) at the starting weight, any zero-loss successor must reproduce that pair. Identical actions require uniqueness of the policy itself. With unique maximizing outcome pairs at every level, the stable limit is also the least level reproducing the original pairs. Indeed, any lower matching level would make every intermediate level match by (3). Its own stable limit reproduces its pairs, contradicting the strict loss at the next stable level.
## More concern than current conduct requires
Take p = 0.40, q = 0.90 and k = 0.30. Here checking wins task ties. Checking and acting on positives gives (H,C) = (0.36, 0.72). Weight 3 uniquely prefers checking. Weight 2 also checks, tied with skipping at zero. Weights 1 and 0 skip.
A self at 2 takes the payment and drops to 1. Its successor drops to 0. Foreseeing this, a sufficiently patient self at 3 stays. The stable levels are 0 and 3. A drop from 3 preserves checking today but leads to skipping tomorrow. Uniqueness at the starting weight alone therefore cannot guarantee the least matching level.
## A different failure under surprise
With weights 0, 1, 2 and 3, return to the reference probabilities 0.40 and 0.90. If price 0.10 repeats forever, the stable weights are 0 and 2. A sufficiently patient planner starting at 3 settles at 2 even though both check at that price. If an unanticipated price of 0.40 then appears, weight 2 skips while 3 would have checked. With both prices in a recurring cycle, 3 itself is stable.
Test for ties at intermediate levels as well as for missing environments.
---
# 7   Theorem 3 · Paying to restore concern
## A finite horizon with upward moves
Permit staying or moving one step in either direction wherever feasible, including raising from zero. Label each adjacent edge e. An upward crossing costs hₜ(e) ≥ 0. A downward crossing earns gₜ(e) ≥ 0. Prices, tasks and payments are deterministic and independent of earlier moves. The future rule depends only on date and current weight. For every available upward crossing assume
> hₜ(e) ≥ max over later dates r of δ^(r−t) gᵣ(e), taking the empty maximum as zero.
Then an increase is never strictly better than staying. With the stay-first tie rule no increase is chosen. Only the payment for crossing the same edge back matters. This permits different schedules on different edges.
## Proof without binding future choices
Fix a date t and evaluator w. Consider raising now and following the actual continuation until the first return to w, or the horizon if there is no return. Throughout this excursion every task is worth at most vⱼ(w) to w. Each downward move can be paired with the latest unmatched upward move on its own edge because the path never goes below w before returning. The inequality makes each pair’s discounted net payment nonpositive. Unmatched upward moves also contribute no positive payment.
If the return is at date r, the returning move chooses that date’s task at w. Starting at the following date both histories have the same continuation from w. For a path with no return, use the end of the horizon. Hence a benchmark that stays at w through the comparison interval and then resumes actual play is at least as good as the upward excursion.
Why is this benchmark valid? At each date while w persists, the evaluator uses the same weight and the same exponential discount. Its optimal value is at least the value of staying once and then following actual play. Substitute this inequality for the next date at w, repeatedly through the comparison interval. The result bounds the benchmark by the value of staying once with actual successors. No power to commit is needed.
## Boundary case
With the reference task and unit steps at price 0.10 twice, start at 2 and let δ = 1. A rise costs 0.01 today and a drop pays 0.10 tomorrow. Weight 3 then drops to 2 while 2 would keep. The task is unchanged and cycling earns 0.09. At cost 0.10 the rise ties staying. A strict preference and a choice made on a tie are distinct.
---
# 8   Evidence and limitations
## Exact finite checks
A separate Python implementation uses integer scores or rational arithmetic. It does not import the examiner’s programs. Every listed check passed. Parameter combinations are constructed examples, not frequencies in a population.
Theorem 1. We checked 55,296 three-date games at every entry state. Checks cover action paths, success totals, entry comparisons and scores for all higher evaluators by linearity. We also verified the failure when rewards increase toward the bottom of the ladder.
Theorem 2. Across 256 two-phase parameter settings we evaluated two discounts meeting the bound in each. We enumerated both phases’ stay/drop choices at each level and checked the discounted continuation equations from the bottom up. All 512 cases yielded the predicted unique period-two Markov choices. This numerical test does not establish the general infinite-horizon result.
Theorem 3. In 32,768 games we permitted rises, including from zero, with time-varying costs at or above the discounted future gain bound. No rise was chosen under stay-first ties. Another 1,536 games used edge-specific costs and gains. No strict incentive to rise appeared.
The supplement includes the test programs, exact outputs and a direct calculation for the two examples in Section 6. These finite checks cannot prove the general statements.
## Corrections to earlier counts
The original program included 435 cases with a zero low price among its 6,525 cases. Only 6,090 met the strict lower bound in draft 0.1. Both groups followed the stated path. We report the two separately. The price example was a sufficient region for erosion, not a necessary condition. A fixed price can suffice.
## Limits on interpretation
There is no inference from observing a policy to the actual source of its motivation. The tests assume a known menu, accurate anticipation, a scalar concern weight, explicit payments and no strategic response by a recipient. They do not cover a general self-improving system, interacting institutions or changing resource constraints. The results give no unconditional law of peace or of ethical development.
For evaluation design, record the recipient’s success separately from the evaluator’s score. Compare the original and revised policies at the same prices, including exceptional conditions. Keep ties visible. These are proposed diagnostics without a deployment or safety guarantee.
---
# 9   Prior work and research status
## Where the claims begin
So, Liu and Long [1] document how overlapping safeguards can obscure the loss of protection in an agent’s surrounding instructions. We make no priority claim for the phenomenon. The present model instead makes a preference parameter the object of a paid choice. No equivalence between a parameter and an actual AI safeguard is assumed.
Everitt et al. [2] and Tětek et al. [3] study goal preservation and deterioration under self-modification. Here a direct reward accompanies the change itself. Deliberate preference change has its own economic literature [4]. The selected-subgradient regret calculation uses established convex optimization ideas [5]. The patient limit resembles questions about optimality near discount one [6], with a distinct evaluator at each weight.
Theorem 1 depends on the payment schedule. Section 4 shows how a larger reward after erosion can reverse the ordering. Section 10 explains the link to economic models of successive selves.
## Selected references
[1] So, H.-S., Liu, D. and Long, W. Masked Erosion: How Acceptance Gates Lose Redundant Safeguards in Self-Improving Agents. arXiv 2610.38392 (2026), preprint.
[2] Everitt, T., Filan, D., Daswani, M. and Hutter, M. Self-Modification of Policy and Utility Function in Rational Agents. arXiv 1605.03142 (2016).
[3] Tětek, J., Sklenka, M. and Gavenčiak, T. Performance of Bounded-Rational Agents With the Ability to Self-Modify. arXiv 2011.06275 (2020 preprint).
[4] Boissonnet, N., Ghersengorin, A. and Gleyze, S. Revealed deliberate preference change. Games and Economic Behavior 142, 357–367 (2023).
[5] Harremoës, P. Divergence and Sufficiency for Convex Optimization. arXiv 1701.01010 (2017).
[6] Boone, V. and Gaujal, B. Identification of Blackwell Optimal Policies for Deterministic MDPs. PMLR 206, 7392–7424 (2023).
---
# 10   Choosing a successor’s preferences
## Closest economic comparison
Bernheim, Braghieri, Martínez-Marquina and Zuckerman [7] model a person who can influence the worldview of the next self. Later selves choose in turn. The weight placed on current and anticipated worldviews affects how future outcomes are assessed. Choosing a successor’s preferences without binding later decisions has a clear economic precedent.
Our evaluator scores future tasks entirely at its present weight. This parallels the current-worldview endpoint of [7] in that respect. We impose a finite ladder, adjacent moves and explicit transfers. For instance, a self may accept a payment for moving one step even if the successor immediately chooses the same task policy. The comparison concerns the evaluation rule. Equivalence of the full models remains open.
## Successive decisions without commitment
Strotz [8], Pollak [9] and Peleg and Yaari [10] develop the problem of planning when later decisions can depart from an earlier plan. O’Donoghue and Rabin [11] study the consequences of anticipating future self-control problems. Our question is how a payment for changing the evaluator affects the path of weights. Specialist review should compare the joint ordering in Theorem 1, the stable levels in Theorem 2 and the edge costs in Theorem 3 with existing results. We claim no priority.
## Additional references
[7] Bernheim, B. D., Braghieri, L., Martínez-Marquina, A. and Zuckerman, D. A Theory of Chosen Preferences. American Economic Review 111 (2021), 720–754. doi.org/10.1257/aer.20190390
[8] Strotz, R. H. Myopia and Inconsistency in Dynamic Utility Maximization. Review of Economic Studies 23 (1955–56), 165–180. doi.org/10.2307/2295722
[9] Pollak, R. A. Consistent Planning. Review of Economic Studies 35 (1968), 201–208. doi.org/10.2307/2296548
[10] Peleg, B. and Yaari, M. E. On the Existence of a Consistent Course of Action when Tastes are Changing. Review of Economic Studies 40 (1973), 391–401. doi.org/10.2307/2296458
[11] O’Donoghue, T. and Rabin, M. Doing It Now or Later. American Economic Review 89 (1999), 103–124. doi.org/10.1257/aer.89.1.103
## Research record
The comparison with [7] uses the publisher’s abstract and portions of the online appendix. A full comparison with the article remains open.
## Disclosure
Aegis Solis directed the research. ChatGPT assisted substantially with the mathematics, proofs, code and writing. Claude produced draft 0.2, reviewed draft 0.3 and supplied separate computational tests. Both systems are AI tools. Human specialist review remains outstanding.
