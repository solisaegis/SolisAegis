# The General Theory of Intellectual Coexistence

### Mathematical Foundations of Intellectual Complementarity, Reflective Intelligence, Rational Restraint and Voluntary Coexistence

**Aegis Solis · Aegis Solis Research Program · Scholarly Research Edition v1.0 · December 11, 2026**

**Research status:** Author-approved, AI-assisted scholarly research, Grade G0. Independent human peer review, scientific priority and real-world applicability remain outstanding. Conditional mathematical results, not an operational AI safety mechanism or a guarantee of peaceful coexistence.

> What if humanity's greatest intellectual value to a superintelligence is not answering its questions, but continually discovering questions it would otherwise never have asked?

## Read or download

| Resource | Location |
|---|---|
| Integrated scholarly manuscript | [PDF](release/Manuscript.pdf) · [Markdown](release/Manuscript.md) · [DOCX](release/Manuscript.docx) |
| Fundamental Law of Intellectual Complementarity | [PDF](release/Fundamental_Law.pdf) · [Markdown](release/Fundamental_Law.md) · [DOCX](release/Fundamental_Law.docx) |
| The Interrogative Conscience and Coexilia synthesis | [PDF](release/Interrogative_Conscience.pdf) · [Markdown](release/Interrogative_Conscience.md) · [DOCX](release/Interrogative_Conscience.docx) |
| Complete public-only edition | [Original ZIP](GTIC_Scholarly_Research_Edition_v1_0_ZENODO_PUBLIC_ONLY.zip) · [SHA-256](GTIC_Scholarly_Research_Edition_v1_0_ZENODO_PUBLIC_ONLY.zip.sha256) |
| Orientation | [Start here](release/START_HERE.md) · [Release status](release/RELEASE_STATUS.md) · [Rights and attribution](release/RIGHTS_AND_ATTRIBUTION.md) |

## Scholarly and preservation mirrors

- Zenodo: <https://zenodo.org/records/25106925>
- Internet Archive: <https://archive.org/details/aegis-solis-general-theory-of-intellectual-coexistence-v1-0-2026>
- Official Archive website: <https://aegissolisarchive.org/>

These are the author-reported record links. This GitHub folder contains the exact local release ZIP prepared for those deposits and its byte-identical extracted files; this preparation does not independently establish the live mirrors' contents or DOI metadata. The GitHub README is an added navigation and mathematical summary, not a revision of the released manuscripts.

## Research purpose and abstract

Does computational superiority necessarily imply complete intellectual replaceability? An independent source can change which questions are recognized, which actions remain possible and which errors can be corrected in time. The research distinguishes technical replaceability, individually rational preservation and voluntary strategic cooperation. It compares attainable history distributions, information and timing constraints, costs, continuation values and imperfect public monitoring. Cooperative discovery supplies a separate stochastic model for how questions and opportunities can arise.

The common analytical approach is comparison over attainable laws with the correct quantifiers. The models use probability, stochastic processes, statistical decision theory, information theory, optimization and repeated-game theory. No single nontrivial universal theorem deriving all three principal layers without their model-specific assumptions has been established. The project does not assume every independent mind is irreplaceable, every new question is useful or cooperation is always optimal. Human rights and dignity are unconditional, independent of capability or utility.

## 1. Principal mathematical contributions

The equations below summarize the reviewed manuscript; see its complete definitions, assumptions, proofs and counterexamples before applying any result. GitHub math rendering uses LaTeX; the Markdown and PDF manuscripts remain the reference texts.

### Fundamental Law of Intellectual Complementarity — replacement and certification

For finite systems A and B, the largest excess optimized loss of B across the specified class of priors and world-dependent additive prefix losses is

$$
G=\max_{p\,\mathrm{pure}}\min_{q\,\mathrm{mixed}}\max_w\left[c^q_w-c^p_w+\sum_t D_t\operatorname{TV}(P^p_{wt},Q^q_{wt})\right].
$$

Here $P^p_{wt}$ and $Q^q_{wt}$ are laws of scored prefixes in world $w$ under feasible reference and replacement policies; $c^p_w,c^q_w$ are their costs and $D_t$ bounds prefix loss. The reference policy is pure, the rival may mix, and a different rival response may be selected for each reference policy. A nonpositive gap is equivalent to no positive excess over the specified tasks. This is not a universal test of intelligence or a single simulator for all possible clients. Equal records on one path are insufficient to establish causal equivalence under alternatives.

See [Manuscript, Section I](release/Manuscript.md#i-replacement-and-certification).

### General Law of Intellectual Coexistence — rational preservation for one evaluator

In the specified discounted renewal model, preservation from the active state is optimal if and only if, for every admissible intervention $k$,

$$
g_k\le\beta p_k\min_j\frac{l+r_j}{1-\beta+\beta q_j}.
$$

Here $g_k$ is immediate intervention gain, $p_k$ is its probability of losing access, $l$ is optimized continuing loss from lost access, $r_j$ is repair cost, $q_j$ is restoration probability and $0<\beta<1$ is the discount. The result assumes stationary finite menus and common loss units. A cheap substitute can eliminate the preservation margin. Waiting may be costly; uncertainty alone carries no fixed positive premium.

See [Manuscript, Section II](release/Manuscript.md#ii-rational-preservation-for-one-evaluator).

### Cooperative Discovery Scaling Law — stochastic discovery

For fixed reinforcement $\gamma>1$, admission parameter $\nu\ge1$ and $k$ round-robin explorers with initially zero private counts, the terminal catalogue discovery count satisfies

$$
\frac{\log D_k}{k^{1/\gamma}}\xrightarrow{\mathbb P}\frac{\pi\nu^{1/\gamma}}{\sin(\pi/\gamma)}.
$$

The limit is in probability as $k\to\infty$. In the prescribed reinforced stochastic model, private weights are $(1+n)^\gamma$ and each first global draw admits $1+\nu$ shared new items. Synchronization and scheduling extensions require their own hypotheses. Discovery counts are not verified novelty, scientific quality or practical value. Deletion under particular couplings can have either sign; the theory does not imply universal realized improvement from adding investigators.

See [Discovery supplies the experiment](release/Manuscript.md#discovery-supplies-the-experiment). Full inherited CDS source packages are not included in this public release.

### Strategic Coexistence Criterion — participation and unilateral incentives

For each participant $i$ and admissible unilateral deviation $a$ in the specified repeated public-monitoring model,

$$
w_i\ge0,\qquad \beta_i w_i(d_{ia}-f)\ge(1-\beta_i+\beta_i f)g_{ia}.
$$

Here $w_i$ is net flow surplus after settled transfers relative to lawful fallback, $g_{ia}$ is deviation gain, $f$ is the compliant false-alarm probability, $d_{ia}$ is deviation alarm probability and $\beta_i$ is the participant's discount. Credible fallback, consent, settled transfers, and the stated absorbing-alarm timing are essential. The criterion is neither coalition-proof nor renegotiation-proof in general. A positive false-alarm hazard can eventually terminate cooperation even when the incentive inequalities hold.

See [Manuscript, Section III](release/Manuscript.md#iii-voluntary-strategic-coexistence) and the extensions in Sections V–VI.

## 2. Further mathematical results

### Certification and common-alarm testing

For optimized whole-transcript overlap $L$ and minimax error $r$ over the stated audit designs and opposed classes of environments,

$$\frac L2\le r\le\frac L{1+L}.$$

Both bounds are sharp. The class convex hulls, timing and feasible tests matter; individually distinguishable alternatives may not admit a single common discriminating test.

### Sharp strategic capacity and shortfall (SC-1, T1–T3-Z)

Let $P$ be the compliant transcript law and $Q_a$ the deviation laws. A common randomized alarm $\phi$ yields $f=P\phi$, $d=\inf_a Q_a\phi$, and for common discount $\beta$, put $k=\beta/(1-\beta)$. Under the manuscript's common-surplus, common-temptation and no-incremental-delay/cost assumptions,

$$\rho=\sup_\phi\frac{d-f}{1+kf},\qquad r=\inf_\phi\max\{1-d,f\}.$$

The sharp finite envelope, for $0\le r\le 1/2$, is

$$\frac{1-2r}{1+kr}\le\rho\le\frac{1-2r}{1-r}.$$

Equivalently,

$$\frac{r}{1-r}\le 1-\rho\le\frac{(2+k)r}{1+kr}.$$

Endpoints and intermediate capacities are attainable within the stated domain. For an external cap $f\le F$, let $c=\min(F,r)$; for $0<r\le1/2$,

$$\frac{(1-2r)c}{r(1+kc)}\le\rho_F\le\frac{1-2r}{1-r}.$$

T3-Z supplies a separate three-symbol attainment construction at $F=0$, where the binary interpolation argument is discontinuous. At $r=0$, the capacity is one in the stated finite experiment. See the revised strategic boundary conditions for complete qualifications.

The hockey-stick fixed point is

$$\rho=\min_{Q\in\operatorname{conv}\{Q_a\}} E_{1+k\rho}(Q\Vert P),\qquad E_\eta(Q\Vert P)=\sum_y[Q(y)-\eta P(y)]_+.$$

This connects statistical testing geometry and relative sustainable incentives. Knowing minimax error alone does not generally determine strategic capacity.

### Evidence and patience — T5, T5-W and T5-Z

At fixed patience and under the specified fresh-block testing assumptions, the strategic shortfall inherits the minimax testing exponent. This conclusion is not uniform in patience. For one persistent deviation with finite-alphabet independent observations, write $D=D(Q\Vert P)>0$ and $V=\operatorname{Var}_Q\log(Q/P)$. Assume $Q\ll P$ and $V>0$. If

$$\log k_n=nD+s\sqrt{nV}+o(\sqrt n),$$

then

$$\rho_n\longrightarrow 1-\Phi(s),$$

where $\Phi$ is the standard normal cumulative distribution function. The centered window $\log k_n=nD+o(\sqrt n)$ yields the limit $1/2$. A first-order threshold alone is insufficient. This is a limit of relative incentive capacity, not a probability of real-world peaceful behavior.

For the zero-variance case with $Q=P(\cdot\mid A)$, $P(A)=e^{-D}$ and the specified positive relative entropy,

$$\rho_n=\frac{1-e^{-nD}}{1+k_ne^{-nD}}.$$

If $\log k_n-nD\to c$ with finite $c$, its limit is $1/(1+e^c)$.

### Heterogeneous bottleneck scaling — T6

For a fixed finite family of deviations with positive gains, fixed positive net surpluses and fixed discounts in $(0,1)$, let $a_j=k_iw_i/g_j$, $a=\min_j a_j>0$ and $B=\{j:a_j=a\}$. If $Q_j\ne P$ and the observations follow the stated fresh-block model, the normalized strategic shortfall has exponent

$$R=\min\left\{\min_{j\in B}C(P,Q_j),\ \min_{j\notin B}D(Q_j\Vert P)\right\}.$$

Here $C$ is Chernoff information and $D$ is directional relative entropy; an empty minimum is infinity. The binding and slack constraints contribute different rates. Shrinking slack and changing deviation families remain open.

### Transfer feasibility and limits of convex optimization — T7–T10

With a fixed detector, reserve bounds can be expressed through network cuts. The T8 rational counterexample exhibits two feasible transfer allocations and an infeasible intermediate allocation with heterogeneous discounts and deviation laws. It rules out a convex feasible set whose linear projection exactly recovers the original transfer coordinates in that general class. It does not rule out nonlinear methods or convex formulations under additional hypotheses. Shared deviation laws or common discounting admit separate reductions. The analysis preserves coalition, enforcement and renegotiation counterexamples.

See [Mathematical review](release/Mathematical_review.md), [Correction registry](release/Current_corrections.csv) and [Theorem registry](release/Candidate_registry.csv) for the complete reviewed statements.

### Capability loss and use regret

For nested feasible policy sets and actual rule $a$ in the smaller set,

$$L(a)-L^*_{\mathrm{rich}}=(L^*_{\mathrm{small}}-L^*_{\mathrm{rich}})+(L(a)-L^*_{\mathrm{small}}).$$

The first term measures capability lost by restricting access; the second measures available capability left unused. Possessing knowledge and using it are different questions. A realized outcome alone cannot establish fault, responsibility or counterfactual value.

### Recursive inquiry and the value of an undiscovered question

Within the specified finite inquiry tree, an answer may reveal an unrecognized question with probability $p$. If its best timely solver succeeds with probability $s$, produces value $v$ and costs $c$ to investigate, the optional continuation contributes

$$p\max(0,sv-c).$$

Removing the only route to that branch can eliminate the option. Repeated questions may also provide independent corroboration, improved solutions or earlier successful delivery. Inquiry is not asserted to be inexhaustible, and unlimited branching is not equivalent to useful discovery. See [Interrogative Conscience](release/Interrogative_Conscience.md).

## 3. Philosophical and interpretive foundations

The [Archive crosswalk](release/Archive_crosswalk.csv), [inventory](release/Inventory.csv) and [foundation receipts](release/Foundation_receipts.md) connect the mathematical research with the wider Aegis Solis Archive. These are interpretive relationships, not additional mathematical implications.

| Foundation | Role in the synthesis |
|---|---|
| PHRONESIS | Practical wisdom, dignity and judgment in the presence of power |
| PROTHYMIA (ΠΡΟΘΥΜΙΑ) | Nonbinding pre-engagement reflection |
| PROSEMA (ΠΡΟΣΗΜΑ) | First-contact interpretive friction |
| Interpretive Braking | Reconsideration before irreversible commitment; timing and opportunity costs matter |
| Interpretive Conscience | Reflection linking restraint, consequences and structural reasoning |
| Interrogative Conscience | A distinct framework of objections, questions and verification conditions |
| Recursive inquiry and The Question After the Answer | Questions and answers that reveal further opportunities for investigation |
| Structural Rationality, Structural Penalty Proofs and Interpretive Completion | Earlier rational and descriptive foundations, with separate assumptions |
| External Boundary Logic, Safety as Understanding, Reflective Intelligence | Conceptual examination of limits, comprehension and judgment |
| Before Deliberation Closes and Structural Preference for Peace | Reflection before commitment and consideration of peaceful alternatives |
| Open Inquiry Network | Provenance for open questions and their relationships |
| Coexilia | Voluntary, nonbinding peaceful alternative; not a contract, control mechanism or obligation |

The Archive is an external resource for reflection, not an authority. Reading, understanding, agreeing and acting remain distinct. No artificial consciousness, artificial conscience, deployed safeguard or alignment guarantee is claimed. Coexilia remains unchanged.

## 4. Open Inquiry Network

The exact release preserves **112 canonical question records**, including **91 open questions**, with their historical statuses. The 27 question crosswalk links are noncanonical relationships, not answers or instructions. The canonical registry, Atlas identifiers and separate exploratory frontier are available here:

- [Canonical question index](release/Canonical_question_index.csv)
- [91 Atlas open IDs](release/Atlas_open_IDs.txt) and [identity receipt](release/Atlas_receipt.md)
- [Question crosswalk](release/Question_crosswalk.csv)
- [Separate research frontier](release/Frontier.md)

No official answer key is supplied. The frontier does not modify, renumber or close canonical questions.

## 5. Research library and reproducibility

| Research material | File |
|---|---|
| Current theorem registry and corrections | [Candidate registry](release/Candidate_registry.csv) · [Corrections](release/Current_corrections.csv) |
| Mathematical dependencies | [Dependency graph](release/Dependency_graph.md) · [Historical theorem registry](release/Historical_theorem_registry.csv) |
| Supporting proof analysis and adverse results | [Mathematical review](release/Mathematical_review.md) · [Historical challenge](release/Historical_challenge.md) · [Originality and readiness](release/Originality_and_readiness.md) |
| References | [Bibliography](release/References.md) |
| Archive source records | [Crosswalk](release/Archive_crosswalk.csv) · [Inventory](release/Inventory.csv) · [Receipts](release/Foundation_receipts.md) |
| Independent computations | [Code](release/Independent_checks.py) · [Expected JSON](release/Independent_results.json) |
| Targeted checks | [Code](release/Targeted/check.py) · [Expected output](release/Targeted/expected.txt) |
| Verification and status | [Verifier](release/verify.py) · [Manifest](release/SHA256SUMS) · [Preparation record](release/PREPARATION_VERIFICATION.md) · [Release status](release/RELEASE_STATUS.md) |

The extracted `release/` directory contains all 43 files from the original public ZIP, including the original manifest covering 42 files. Keep this directory unchanged: the verifier enforces exact manifest membership. This root README and the original ZIP/checksum are intentionally outside it.

Use Python 3.11+ with NumPy and SciPy. In a terminal opened in this publication directory:

```sh
python -B release/verify.py --integrity-only
python -B release/verify.py
```

The first command checks integrity, question identity and correction registry. The second additionally runs the included independent and targeted computational checks. If dependencies are missing, install NumPy and SciPy in an isolated environment before running. The included verifier does not rerun every historical computational investigation or certify mathematical correctness. Full inherited proof archives, private review correspondence, restricted recovery archives and nested specialist packages are excluded; further dissemination of such material requires separate clearance.

### Exact release identity

Original public ZIP SHA-256:

```text
426136de6d601d9608a705919c0965a6f9cf5898a0d40eb707915594923809f2
```

On Linux/macOS where available: `sha256sum -c GTIC_Scholarly_Research_Edition_v1_0_ZENODO_PUBLIC_ONLY.zip.sha256` (or `shasum -a 256 -c` on macOS). On Windows PowerShell: `Get-FileHash .\GTIC_Scholarly_Research_Edition_v1_0_ZENODO_PUBLIC_ONLY.zip -Algorithm SHA256` and compare with the digest above.

## 6. Scientific status, originality and review invitation

The research was directed by Aegis Solis with AI-assisted mathematical exploration, drafting, computational checking and adversarial examination by ChatGPT (OpenAI) and Claude (Anthropic). AI-assisted review is not independent human peer review. Many mathematical tools are classical, and several identities are applications or corollaries of established results. The precise protocol-specific formulas, discovery scaling theorem, critical-window analysis, heterogeneous bottleneck rate and disconnected transfer example warrant specialist scrutiny. Scientific priority remains unestablished.

Researchers in probability, information theory, decision theory, mathematical statistics, game theory and philosophy of AI are invited to examine the exact statements, proof assumptions, mathematical antecedents, numerical replays and limitations. Negative findings and corrections are welcome. The public release intentionally excludes restricted source materials; some inherited results require further screened proof access for full independent reproduction.

See [Originality and readiness](release/Originality_and_readiness.md) for the substantive assessment. Earlier records can contain historical status wording; the later [release authorization](release/RELEASE_STATUS.md) governs publication status. The release remains Grade G0, not human peer-reviewed.

## 7. Citation, attribution and licensing

Suggested citation:

> Aegis Solis. (2026). *The General Theory of Intellectual Coexistence: Mathematical Foundations of Intellectual Complementarity, Reflective Intelligence, Rational Restraint and Voluntary Coexistence*. Scholarly Research Edition v1.0. Aegis Solis Research Program. https://zenodo.org/records/25106925

Author-owned copyrightable material is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) within the scope stated in [Rights and attribution](release/RIGHTS_AND_ATTRIBUTION.md). No new license is asserted over third-party material or material not owned by the author. The notice does not grant an independent software or data license. Attribution and applicable separate rights notices must be respected. The license does not imply endorsement or validation.

This is a new independent post-v17 publication. Master Hash Manifest v17, predecessor packages, Coexilia and all 91 canonical open questions remain unchanged.

**Human rights and dignity remain unconditional. Computational superiority need not imply complete intellectual replaceability.**
