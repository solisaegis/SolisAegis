# Technical supplement · v1.0

## Identical prices can conceal different decisions

With p = 0.40 and q = 0.90, the positive signal has probability 0.42. At both weights below, acting only on a positive signal is optimal conditional on buying information. Before paying, this gives 0.36w − 0.42. The best uninformed score is max(0, 0.40w − 1).

| Weight | Informed before price | Uninformed | Difference | Choice at k ≥ 0.46 |
|---|---|---|---|---|
| 3 | 0.66 | 0.20 | 0.46 | Act |
| 22/9 | 0.46 | 0 | 0.46 | Skip |

The default tie rule in Section 1 selects the uninformed option at equality. A checking-first convention changes that boundary. Under either convention the same willingness to pay can coexist with different conduct above the threshold.

## Value of sample information

Fix the weight before the task. For each signal z the expected contribution from acting is w times the joint probability of success and z, less the probability of z. Skipping contributes zero. Maximizing separately and adding gives the gross informed score in Section 1. Ignoring the signal is feasible, so the gross advantage over the best uninformed policy is nonnegative. Buying is strictly optimal when that advantage exceeds the price. This calculation assumes a risk-neutral score, exogenous signal and the same action menu after either signal. For background see R. A. Howard, [Information Value Theory](https://doi.org/10.1109/TSSC.1966.300074) (1966).

## Section 6 · Why the extra weight survives

Set the constant gain to 0.01 and the discount to 0.90. Under the checking-first rule at price 0.30 the only positive cycle loss in the recursion is 0.36. The sufficient bound holds since 0.90³ × 0.36 = 0.26244 exceeds 0.003. From weight 2 the two payments total 0.019 in present value and incur zero task loss to that evaluator. From weight 3 a drop leaves the first task unchanged. Skipping begins one date later. The loss at weight 3 totals 0.36 × 0.90 / 0.10 = 3.24, against payments of 0.0271. Waiting any finite number of dates multiplies the net loss of 3.2129 by a positive discount factor. Staying forever wins.

The accompanying mirror.py directly compares stationary continuation values without using the stable-level recursion. It also checks the ten percentage point reduction in the first example.

© 2027 Aegis Solis · CC BY-ND 4.0 · https://creativecommons.org/licenses/by-nd/4.0/
