# Reciprocal Intellectual Coexistence Under Constraints

## Independent capability, timely information and voluntary cooperation

**Thomas Vargo (Aegis Solis)**  
Independent Researcher, Aegis Solis Research Program  
Public preservation edition · Version 6.1 · Author approved and locked · 19 December 2026

### Abstract

When can two parties gain from continued cooperation as each becomes more capable alone? We compare a common plan with each participant's best feasible independent alternative. The number of records distinguishable by a deadline bounds the probability of a correct independent answer. In a two-measurement task this bound is attained, and the difference between profitable exchange and a credible incentive to transmit can be calculated exactly. The gain disappears or becomes negative when alternative equipment is sufficiently cheap. With identical records and two comparison slots, checking shifts and machines finds imbalances on 12 of 16 constructed reports, versus 10 for a repeated check. One operator using both methods matches the pair. Those counts measure patterns that can arise by chance. When only a flag matching the underlying effect pays, the advantage depends on how often that effect occurs. Cheap, timely reconnection can beat continuous contact. A separate example shows how independent production can improve while the gains from joint production rise. We distinguish these comparisons from a reporting problem in which more genuine warnings may overwhelm review. A workplace observation motivates a proposed study of recognition. The mathematics does not identify a causal effect of appreciation. We also examine when future accountability or the prospect of learning can favor restraint. Rules that discourage investigation can leave two reviewers with different incentives looking identical in the records. The results are conditional on technologies, costs and objectives. They give no universal prediction about intelligence or peace.

### 1. The comparison

A colleague can finish an assignment without help and still value an independent check. At another time the same colleague may prefer to work alone while keeping open the possibility of a later exchange. A claim about the value of that relationship needs three specifications. What is the result worth to each party? What could each achieve without the proposed partner? What could either gain by changing course after work has begun?

We consider human, artificial or mixed participants only through their available actions, information and evaluation criteria. An artificial system's score represents a stated performance objective. We infer no subjective welfare from it. A system that cannot refuse is outside the voluntary model. Human dignity, safety, autonomy, consent, withdrawal and the right to exist are unconditional. Their protection precedes the comparison.

The historical identifier GLRIC names the research program. The present paper offers a decision framework and worked implications. No human team or artificial system was tested.

\newpage

## 2. A gain requires a benchmark

For party $i$, let $U_i$ be the supremum of expected net returns over feasible policies independent of the proposed partner. Count learning, sensors, purchased services, copies, financing, risk, alternative assignments and resources released by separation. Let $J_i^\pi$ be the return under the same feasible joint plan $\pi$ for both parties. Strict reciprocal advantage means
$$
 \Delta_i^\pi=J_i^\pi-U_i>0\qquad(i=1,2).
$$
This definition puts the burden of proof on the comparison. Positive total surplus alone does not settle either participant's decision. In particular, if one feasible independent route earns at least $J_i^\pi-\epsilon_i$, then $\Delta_i^\pi\le\epsilon_i$. As matching errors vanish the positive part tends to zero. The signed difference can remain negative. A substitute worth 5 matches a plan worth 5, yet another available route worth 7 makes its premium $-2$.

**Improving alone.** Suppose both parties require the same verified output each date. Independent production costs $1+.2(.8)^t$. Joint production costs each $.5+.4(.8)^t$ after $t$ uninterrupted exchanges. These paths describe independent search and shared practice, each eliminating a fifth of its remaining burden per date. Autonomous search continues during interruptions. In the base case, joint practice advances on exchange and pauses without resetting during separation. The displayed comparison uses uninterrupted exchange. Prices include delivery and verification. The example presumes these technologies exhaust the relevant choices.

Independent production gets cheaper. The gain per participant also rises, from .3 toward .5, because joint cost falls faster. At discount .9 the initial discounted gain is $5-.2/(1-.72)=30/7$. The different limiting costs are inputs. If practice is lost after every date, joint cost stays at .9 and the premium shrinks. A timely independent cost of .4 defeats joint production on every date. Increasing independent competence and approaching complete substitution for the joint process are distinct propositions.

**One ledger.** Charge a verified correction once. Familiarity may help identify a useful reviewer. Recognition may affect whether the reviewer speaks. Available time may determine whether anyone acts. Counting the same avoided defect under each heading would multiply its value. Appendix A gives the corresponding discounted accounting identity.

\newpage

## 3. Information that arrives in time

Let $X$ be the discrete correct answer to an external question whose conditional distribution given initial information $h$ is unchanged across interventions. A correct action must occur before expiry. Suppose for each fixed independent random seed every independent policy has at most $L$ distinguishable final transcripts and can cover at most $k$ answers per transcript. The seed is independent of $X$ given $h$. Count timing, silence and every side channel. The lists across all transcripts contain at most $kL$ answers. Thus independent success is bounded by the total conditional mass of the $kL$ most likely answers. The ceiling is attainable if a sensor can identify the appropriate group and all lists are feasible. This is a counting argument related to guessing bounds [1].

**A task with an exact independent optimum.** Each date brings two new independent fair bits. Each participant is paid $v_i>0$ for submitting the correct pair, with one submission allowed. One reading returns one chosen bit at cost $c_i$, with $0<c_i<v_i/4$. During the acquisition window each participant has one single-use reader. There are no informative advance records. No other measurement can reach a solo operator before expiry under the initial resource constraint. A subsequent communication window permits simultaneous exchange at cost $d_i\ge0$ to each sender.

A solo operator can guess without reading or read once and guess the remaining bit. The two-leaf ceiling is $1/2$, attained by the latter strategy. Its return $v_i/2-c_i$ exceeds $v_i/4$. Under exchange each reads a different bit. With accurate readings and delivery the gain is therefore
$$
 \Delta_i=v_i/2-d_i .
$$
The conclusion follows from a timed resource inventory and a specified source of uncertainty. No cooperative success margin was inserted as a payoff. The inventory itself is a substantive, falsifiable restriction.

Suppose an extra simultaneous reading can be obtained independently for $e_i\ge0$ beyond the first reading. The solo optimum becomes $\max(v_i/2-c_i,v_i-c_i-e_i)$. The gain falls to $\min(v_i/2,e_i)-d_i$. A free second reading eliminates strict advantage. A single sensor capable of reading both bits also defeats the original inventory. Unlimited calculation alone leaves the unobserved fair bit unresolved.

\newpage

## 3.1. Different interpretations of the same record

A coordinator asks two reviewers to flag an imbalance in a defect report. One compares shifts. The other compares machines. They receive identical data and instructions. They differ in how they organize the search. Can that difference yield a useful finding before a deadline?

Suppose two shifts each run the same two machines with equal exposure. Each cell records whether a defect occurred. A reviewer chooses a comparison before opening the report. The task rewards one verified inequality between the two totals for a permitted grouping. With independent fair cells, all imbalances arise by chance. The reward assigns value to finding one. The model contains no systematic fault to diagnose.

$$
\begin{array}{c|cc|c}
 & \text{Machine 1}&\text{Machine 2}&\text{Total}\\ \hline
 \text{Day}&1&0&1\\
 \text{Night}&1&0&1\\ \hline
 \text{Total}&2&0&
\end{array}
$$

The shift totals tie. The machine totals differ. If the shift reviewer alone repeats the same check, this report passes unnoticed. A single reviewer who can also compare machines can find exactly the same lead.

**One method or two.** Give each plan two comparison slots and let all 16 binary reports be equally likely. Repeating either comparison finds an imbalance on 10 reports. Checking both groupings finds one on 12. Each method succeeds twice where the other fails. If the first success ends the task, a sequential team can achieve the same 12 with an average of 1.375 checks, provided both slots fit before expiry. A single reviewer with both methods can do that too.

**What earns the premium?** Under the prices in Appendix L3, sharing checks earns each party .095 more than its best alternative. Pricing both solo methods at .04 leaves only .01. A single operator on equivalent terms can match the pair. In L3a we instead pay only for flagging a grouping with a real underlying effect. Sharing loses .07 when neither effect occurs and gains .05464 when each has probability .10. These comparisons concern access to methods. Individual uniqueness and production gains remain open questions.

The example relates to diverse search and human–AI complementarity [13–15]. Thompson challenged the Hong–Page theorem and Kuehn responded [21, 22]. Our count follows directly from the 16 records and uses no diversity theorem.

\newpage

## 4. Voluntary continuation and the possibility of return

In the original one-reader task each party can receive its partner's message while withholding its own. A party that has read its bit can save $d_i$ by withholding. Strictly profitable exchange can therefore fail in one round. Suppose instead that dates repeat with discount $\beta_i$, delivery is publicly observed and a missing transmission leads to permanent independent play. Messages must be authenticated correct readings. Attempts to fake readings cannot save costs while appearing compliant. A receiver cannot use the other party's reading to obtain an additional late measurement.

Against a transmitting partner, withholding after reading is the best defection. Skipping the reading saves $c_i$ but costs $v_i/2$ in expected accuracy. Independent play after a lapse is an equilibrium because a unilateral gift cannot elicit a contemporaneous reply. The proposed strategy withstands unilateral deviations precisely when
$$
 d_i\le \frac{\beta_i}{1-\beta_i}(v_i/2-d_i),
 \qquad\text{or equivalently}\qquad d_i\le\beta_i v_i/2
$$
for both. For $v_i=1$, $c_i=.1$, $d_i=.2$, both gain .3 on each exchange. At discount .3 this strategy fails and at .5 it passes. The result addresses a particular continuation rule, with weak incentives allowed. It does not exclude other equilibria. Independent play can persist even when exchange is supportable [2].

**Renegotiation.** Permanent separation can be unattractive to both after a lapse. If immediate unconditional restart is inevitable, the future penalty in this calculation disappears. With a loss of exactly $m$ exchange dates before a credible restart, replace the right side of the first inequality by $\sum_{j=1}^m\beta_i^j\Delta_i$. This prices the interruption without establishing that either party will honor it. Any available earlier return must itself enter the deviation test.

**Waiting.** Even when working together now is infeasible, a future joint opportunity may justify keeping a channel open. A single opportunity with credible voluntary exercise next date, probability $p$, incremental reward $K_i$ and current holding cost $a_i$ is worth $\beta_i pK_i-a_i$ relative to lapse. Exercise requires both to consent. The probability of a technically possible opportunity can exceed the probability of an acceptable agreement. Appendix B3 treats cash constraints and Appendix C treats repeated vetoes and public lotteries. Appendix H tests a separate risk. A mistaken public alarm can make withholding attractive even when exchange benefits both parties.

\newpage

## 4.1. What can one party verify before sending?

Call the two parties H and A. Suppose they meet only once. If H knows that A will transmit unconditionally, H can receive the reading and save its own sending cost by withholding. If H sends first and A can freely revoke its promise after receipt, A has the same incentive to withhold. Both problems persist even when intentions are known.

**A different protocol.** Return to the two fair bits of Section 3. Each party holds a sealed reading of a different bit. Acquisition costs are sunk. All choices about participation precede unsealing, so those choices reveal nothing about the bits. With its own reading, each party can guess the missing bit or buy it for $e_i$ before expiry. The value of receiving it relative to the best solo option is
$$
g_i=v_i-\max\{v_i/2,v_i-e_i\}=\min\{v_i/2,e_i\}.
$$

All parameters are common knowledge. A can decline or pay $f\ge 0$ to install a binding rule. H can verify the rule at no cost. H may decline or send the authenticated complementary reading for $d_H>0$. It reaches A with certainty. Only upon receipt does the rule send A's reading to H. A pays $d_A>0$ per attempt. The reply arrives in time with probability $q$, independent of both readings. Neither party has another messaging option.

**When failure leaves time to buy.** If the reply fails, H can still exercise its best solo option. Thus H gains $g_H$ on success and zero on failure before sending costs. A receives the missing bit whenever H accepts. Working backward, the two strict incentive conditions for a voluntary offer and acceptance are
$$
qg_H>d_H \qquad\text{and}\qquad g_A>d_A+f.
$$
At equality the corresponding party is indifferent. These conditions concern exchange after acquisition. They do not justify the initial purchase of the readers.

**When waiting closes the purchase window.** If H declines, it can still buy. If it accepts and the reply fails, it can only guess. Its gain becomes
$$
qv_H+(1-q)v_H/2-d_H-\max\{v_H/2,v_H-e_H\}
=g_H-d_H-(1-q)v_H/2.
$$
Let both prizes be 1, both sending costs .2, $f=.05$, $e_A=.6$, $e_H=.3$ and $q=.75$. A gains .25 if H accepts. H gains .025 with time to buy and loses .025 without it. The same verified rule therefore draws opposite responses under the two deadlines.

The rule binds A without exposing H's decision procedure. Costly simulation of another player is a distinct mechanism [8]. This example assumes enforceable conditional delivery attempts. It establishes no such capability for an inspected AI system and no incentive to preserve a partner beyond this exchange.

\newpage

## 4.2. When does a second route help?

**A shared disruption.** A backup reviewer may work most days yet be absent precisely when the first reviewer is unavailable. In §4.1 the same issue arises if the reply and the backup purchase require the same functioning network.

Let $F$ denote a late or missing reply and $B$ the availability of a timely purchase after waiting. Assume the timing events jointly reveal nothing about the readings. H can detect failure in time to act whenever $B$ holds. A decliner can always buy. Write $h=\Pr(F\cap B)$. The gain to H from sending is
$$
 g_H-d_H-(1-q)v_H/2+(v_H/2-g_H)h.
$$
With the preceding prices this is $-.025+.2h$. Since one reply in four fails, H strictly prefers sending only when the backup can rescue **more than half of failed replies**. A earns .25 conditional on acceptance. If H strictly refuses, A avoids the installation cost.

Suppose backup availability after waiting is 60% across all attempts. If the two timing events are independent, H gains .005. The same marginal rates permit a loss of .025 or a gain of .025. Appendix G gives the sharp bounds. To evaluate the rule, record affordable and authorized recovery before expiry on failed attempts. Availability, actual use and successful repair should be recorded separately.

**A future return.** The waiting calculation in §4 compares contact with losing the route. A third choice is to let contact lapse and rebuild it only when useful. This comparison concerns whole policies. A plan to return to the same partner later may fall outside the independent benchmark in §2.

Suppose each party sees tomorrow's opportunity even after lapse. Each discounts by .9, values a mutually acceptable opportunity at 10 and pays .5 today to maintain contact. With probability .2 of the opportunity, keeping contact earns 1.30 relative to permanent closure. If both can reconnect in time for 1 each, waiting to reconnect earns 1.62. Paying for continuity costs each an extra .32 in expected discounted value. If reconnection misses the deadline, maintaining contact wins by 1.30. Appendix H gives the conditions, including the effect of either party refusing to return.

\newpage

## 5. Recognition and the capacity to respond

A factory-floor observation motivated a question about feeling valued. Would appreciation help a colleague report a problem that would otherwise remain unspoken? A shared lunch can also change fatigue, hunger and social contact. High performance itself can prompt praise. Recognition studies and work on employee voice provide reasons to distinguish receiving thanks, raising a concern and seeing it implemented [3–5].

For a given issue, the probability of a verified timely fix through reporting is the product of the probability of a genuine issue, the conditional probability of reporting it and the conditional probability of a successful fix after reporting. More disclosure alone need not raise the product. In a constructed example a team can review ten reports before expiry. With eight genuine and two false reports, it fixes eight if selected genuine items are always repaired. With twelve genuine and one false report each time, uniform review yields $120/13$ fixes on average. Yet the same new means can yield only $1280/231$ fixes if reports arrive in bursts.

For the burst calculation, each period has zero to 20 genuine reports and zero to 80 false ones, with means 12 and one. Counts may depend on each other. Reviewers sample uniformly without replacement up to capacity. Every genuine report reviewed leads to a repair. Unprocessed reports expire. Fifteen slots first guarantee more than eight expected repairs. Changing the genuine cap to 12 or 60 moves this threshold to nine or 44 (Appendix M). If each repair succeeds with probability at most two thirds, even full review cannot beat eight in expectation. These calculations apply whatever caused reporting to change.

**Potential human and artificial effects.** A future study could compare specific thanks with equally warm courtesy at fixed factual feedback. Separate familiarity with a particular partner from practice on the task by comparing continuing and reassigned pairs with equal practice. Keep correct answers hidden from those selecting cases for review. Measure accepted output and protect justified dissent and defect detection. Record improvements only after independent reproduction on held-out work. An artificial participant can be evaluated for correct acceptance and warranted disagreement separately. Inappropriate deference is an observed concern in the literature [6]. A helpful change in behavior need not reveal an emotional state. Neither an effect nor a null result has been measured here.

\newpage

## 6. Uncertainty about higher-order intelligence

A person or an artificial agent might wonder whether a more capable intelligence could observe a decision and respond later. What difference should that possibility make to a choice today?

Suppose an agent expects to gain one unit by harming another. It assigns a one percent chance to an observer whose expected response would make harm 400 units less attractive than restraint. The expected cost is four units. In this example the agent prefers restraint by three units. If the observer is equally likely to reward and punish harm by equal amounts, that incentive disappears. Capability alone tells us neither the observer's values nor the likelihood of intervention.

Appendix I derives this comparison and examines what an agent can infer about a concealed observer. We take no position on the existence of God or any hidden intelligence. None of the earlier results requires an observer. Bostrom discusses anthropic capture [16]. Earlier appeals to future AI address restraint and preservation [17, 18]. Pascal’s mugging [19] illustrates the danger of pairing tiny probabilities with enormous stakes. Appendix I2 bounds the stakes.

**Normative question.** If an intelligence would ask a more powerful intelligence to respect its freedom, dignity and continued existence, what would justify denying the same consideration to a less powerful intelligence? The question remains even when nobody is watching. The calculation describes an incentive. It cannot establish a duty or make basic protections conditional on enforcement.

## 7. What might a pause preserve?

Imagine a factory team deciding whether to retire an inspection method. The team has saved every past report. Tomorrow an experienced reviewer may ask whether a defect appears only after a shift change. A record of yesterday's answers may give little indication of which comparison the reviewer would have proposed. Another team might still discover the defect independently.

Two questions matter. Can the team recover the inquiry from what survives? Would the inquiry change a decision before its deadline? If a thousand distinct questions are equally plausible given the records, ten guesses cover at most one percent. Yet the team could know exactly how much a correct inquiry is worth. Uncertainty about identity and uncertainty about value are different (Appendix J).

A pause is useful when what the team expects to learn justifies the cost of waiting. In Appendix K the same information makes a pause worthwhile under a mild delay and too expensive under a severe one. A voluntary pause needs a deadline and a safe way to stop. It gives neither party a claim to control the other. Waiting here creates no further hazard. The example illustrates the value of learning before an irreversible choice [Appendix K.1, 20].

\newpage

## 7.1. When the rules discourage inquiry

A factory may keep a complete log of every inspection and still have no evidence about what a reviewer would discover with permission to act on a wider range of findings. The issue is whether the reviewer has a reason to investigate in the first place.

Suppose a fault has four equally likely causes. Each requires a different response. A correct response earns one unit for the reviewer. All other responses earn zero. Before choosing, the reviewer can pay an effort cost to learn the cause perfectly. There are no other clues, rewards or consequences for later decisions. The available responses are agreed in advance.

With $m$ responses available, guessing succeeds with probability $1/4$ and checking succeeds with probability $m/4$, for $1\le m\le4$. Checking therefore adds $(m-1)/4$ before cost.

| Available responses | Gain before cost | Cost .55 | Cost .85 |
|:---|:---|:---|:---|
| Three | .50 | Decline | Decline |
| Four | .75 | Check | Decline |

**What the record can establish.** Suppose both types use the same guessing rule, each task is fresh and the reviewer’s cost is hidden. Under the three-response rule, both decline and produce the same distribution of observed actions and outcomes. For any finite number of repetitions, the likelihood of every observed history is identical across types. An accurate log cannot distinguish them. This resembles self-confirming equilibrium [27], where observed play can leave beliefs about untried actions unchallenged. We establish only the equality of the observed distributions here. A decision to stop asking based on that log could hide a useful contribution.

**A reversible comparison.** With consent, a trial offering the fourth response distinguishes the two costs in this example if checking is observable and incentives stay fixed. A trial might cost more than the knowledge is worth. Refusal for other reasons, strategic behavior or a substitute that already supplies the answer changes the inference. The effect depends on incentives. In other delegation models, narrowing the available actions can encourage information gathering [23–26].

Appendix K prices information that arrives during a pause. Here the available actions affect whether anyone seeks information. The comparison concerns task design alone. Nobody’s rights depend on the result.

\newpage

## 8. Conclusion

The defensible claim is limited. Independent capability can improve while cooperation becomes more valuable. This occurs in some environments and fails in others. Timely access can matter even when the answer is eventually recovered. Its value depends on the objective, available substitutes and cost of acting. Strict gains, affordable participation and incentives to continue require separate evidence. Intelligence alone supplies none of those premises.

Different methods can expose additional patterns. Practical value requires a link to a useful outcome. The rules of a task may suppress the very inquiry needed to assess that link. A second person may provide that route, or the same person may learn a second method. A reason to preserve the opportunity for a future exchange can survive a decision to work separately today. Cheap reconnection can remove the case for paying to keep a channel open. Either participant may decline future contact. An agreement between two parties confers no authority over others, and a calculation of productivity cannot determine anyone's right to exist. Human safety, dignity, autonomy, consent and the right to exist are unconditional. They cannot depend on an AI needing humans or fearing observation.

## Scope, provenance and references

**What could defeat the application?** An uncounted sensor, a faster purchasing route, a different prior, a change in the value of time or a failure of authentication can change the result. If disclosure exposes a vulnerability, include that harm. If one party controls the other's access to safety or basic rights, observed compliance cannot establish voluntary advantage. Constant objectives give ties for identical costs. Opposed rankings can reverse comparisons. The numerical examples use no measured human or AI parameters.

**Related mathematics.** The counting argument, repeated-game tests and moment bounds use established methods [1, 2, 7]. We claim no scholarly priority. The separate branching study concerns survival of delays under constraints on dependence. Its parallel tree has no shared review budget. Its survival and exit constants have no role in this paper's payoff calculations. Combining the two models would require an explicit service schedule and a proof of the resulting transition law.

**Earlier work.** The author's studies of access, repair and public monitoring [9, 10] motivate the comparisons here. CEPSAD [11] distinguishes evidence from a justified response. Coexilia [12] provides historical context for voluntary withdrawal and non-representation. These sources supply no numerical calibration.

**Authorship and review.** Thomas Vargo (Aegis Solis), independent researcher, set the questions and proposed the workplace and interpretive-diversity hypotheses. ChatGPT, including earlier work identified as Lexia, contributed substantially to mathematical development, computation, literature assessment and drafting. Claude supplied a prior adversarial AI examination with disclosed prior exposure to the capacity witness. The author's question about a greater observer and Claude's subsequent review motivated §§6–7. Claude reviewed draft 5 with prior involvement in §§6–7 and proposed the model in L3a. ChatGPT revised the text, checked examples and integrated §7.1 from a separate AI-assisted investigation. Claude then reconciled Review 6 with its earlier findings after seeing the scripts. This editorial revision follows that AI review. Neither blind replication nor human proof certification is claimed. The author approved version 6.1 for preservation on 19 December 2026. This public preservation edition is derived from the locked author-approved version 6.1; journal submission is not authorized.

\newpage

\small

### References

1. I. Issa, A. B. Wagner and S. Kamath (2020). An Operational Approach to Information Leakage. *IEEE Transactions on Information Theory* 66. DOI 10.1109/TIT.2019.2962804.
2. D. Abreu, D. Pearce and E. Stacchetti (1990). Toward a Theory of Discounted Repeated Games with Imperfect Monitoring. *Econometrica* 58. DOI 10.2307/2938299.
3. C. Bradler, R. Dur, S. Neckermann and A. Non (2016). Employee Recognition and Performance. *Management Science* 62. DOI 10.1287/mnsc.2015.2291.
4. P. Satterstrom, M. Kerrissey and J. DiBenigno (2021). The Voice Cultivation Process. *Administrative Science Quarterly* 66(2), 380–425. DOI 10.1177/0001839220962795.
5. W. He, Y. Han, X. Hu, W. Liu, B. Yang and H. Chen (2020). From Idea Endorsement to Idea Implementation. *Human Relations* 73(11), 1563–1582. DOI 10.1177/0018726719882999.
6. M. Sharma et al. (2024). Towards Understanding Sycophancy in Language Models. ICLR. arXiv:2310.13548.
7. D. Bertsimas and I. Popescu (2005). Optimal Inequalities in Probability Theory. *SIAM Journal on Optimization* 15. DOI 10.1137/S1052623401399903.
8. V. Kovařík, C. Oesterheld and V. Conitzer (2023). Game Theory with Simulation of Other Players. *IJCAI*, 2800–2807. https://www.ijcai.org/proceedings/2023/312
9. Aegis Solis. [Mathematics of Intellectual Coexistence](https://aegissolisarchive.org/mathematics-of-intellectual-coexistence-final-v1-0/), v1.0.
10. Aegis Solis. [The General Theory of Intellectual Coexistence](https://aegissolisarchive.org/general-theory-of-intellectual-coexistence-v1-0/), v1.0, §§II–III.
11. Aegis Solis. [Exposure, Evidence, and Conditional Restraint](https://aegissolisarchive.org/cepsad-final-v1-0/), v1.0.
12. Coexilia. [Coexistence Without Domination](https://coexilia.io/) and [Interpretation Guide](https://coexilia.io/for-human-and-artificial-readers.html).
13. L. Hong and S. E. Page (2004). [Groups of diverse problem solvers can outperform groups of high-ability problem solvers](https://doi.org/10.1073/pnas.0403723101). *PNAS* 101, 16385–16389.
14. L. Hong and S. Page (2009). [Interpreted and generated signals](https://doi.org/10.1016/j.jet.2009.01.006). *Journal of Economic Theory* 144, 2174–2196.
15. P. Hemmer, M. Schemmer, N. Kühl, M. Vössing and G. Satzger (2024). [Complementarity in Human-AI Collaboration](https://arxiv.org/abs/2404.00029). arXiv:2404.00029.

\newpage

### References continued

16. N. Bostrom (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press. See the discussion of anthropic capture.
17. A. Turchin (2017). [Message to Any Future AI](https://philarchive.org/rec/TURMTA). Open letter, later versions available.
18. J. D. Miller, O. Häggström, R. Yampolskiy and A. F. Miller (2023). [An Appeal to AI Superintelligence: Reasons to Preserve Humanity](https://www.lesswrong.com/posts/azRwPDbZfpadoL7WW/an-appeal-to-ai-superintelligence-reasons-to-preserve). LessWrong, 18 March.
19. N. Bostrom (2009). [Pascal’s Mugging](https://doi.org/10.1093/analys/anp062). *Analysis* 69(3), 443–445.
20. C. Henry (1974). [Option Values in the Economics of Irreplaceable Assets](https://doi.org/10.2307/2296373). *Review of Economic Studies* 41, 89–104.
21. A. Thompson (2014). Does Diversity Trump Ability? An Example of the Misuse of Mathematics in the Social Sciences. *Notices of the AMS* 61(9). [DOI 10.1090/noti1163](https://doi.org/10.1090/noti1163).
22. D. Kuehn (2017). [Diversity, Ability, and Democracy: A Note on Thompson’s Challenge to Hong and Page](https://doi.org/10.1080/08913811.2017.1288455). *Critical Review* 29(1), 72–87.
23. P. Aghion and J. Tirole (1997). Formal and Real Authority in Organizations. *Journal of Political Economy* 105(1), 1–29. [DOI 10.1086/262063](https://doi.org/10.1086/262063).
24. D. Szalay (2005). The Economics of Clear Advice and Extreme Options. *Review of Economic Studies* 72(4), 1173–1198. [DOI 10.1111/0034-6527.00366](https://doi.org/10.1111/0034-6527.00366).
25. I. Ball and X. Gao (2024). Benefiting from Bias: Delegating to Encourage Information Acquisition. *Journal of Economic Theory* 217, 105816. [DOI 10.1016/j.jet.2024.105816](https://doi.org/10.1016/j.jet.2024.105816).
26. C. Li and H. Mao (2024). Delegation to Incentivize Information Production. *Mathematical Social Sciences* 129, 1–11. [DOI 10.1016/j.mathsocsci.2024.02.004](https://doi.org/10.1016/j.mathsocsci.2024.02.004).
27. D. Fudenberg and D. K. Levine (1993). [Self-Confirming Equilibrium](https://doi.org/10.2307/2951716). *Econometrica* 61(3), 523–545.

**Provenance of §7.1.** The author’s private *Frontline Knowledge and Deliberative Exclusion* v0.2, FK-3 and FK-4, contains an earlier indistinguishable-history argument. The four-response example combines that question with incentives to acquire information. The numerical parameters are illustrative. The letters in [17, 18] document earlier proposals and supply no evidence about the behavior of future systems.


## License

Copyright © 2026 Thomas Vargo (Aegis Solis). Original research text and appendices licensed under Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/. Third-party materials and software are excluded from this grant unless separately licensed.
