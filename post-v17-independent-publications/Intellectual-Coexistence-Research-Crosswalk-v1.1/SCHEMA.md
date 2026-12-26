# v1.1 schema
Reading editions contain original-source digest, reading-edition digest, source authority, license scope, and conversion status. Private and public provenance headers can differ; each has its own exact digest. Typography reconstruction preserves extracted words, not necessarily equations, figures or tables. No proof or page-by-page certification.
Core_document_map connects each reviewed candidate document to source sections and a reading route. Mapping is a source-context index, not claim-level verification. Private excerpts are preserved for assessment. The public map has no excerpts and holds opaque references where required. Source section/page labels must be checked against the canonical source.
Master_research_questions replaces the misleading unanswered label, preserving source-reported status separately from registry_category. Known-answer reproductions and answered/partial/open/historical entries are distinct. G0 and human_verified=false mean no qualified human validation. Question-like discovery records remain private and unadjudicated.
Relation_dictionary defines editorial navigational labels; no edges are proofs. Refer to the individual rationale and source context; no universal guarantee or operational authority.

Research-question categories corrected against source-reported statuses. Unexamined, examined limitation, open, answered, partial and specialist requirements must not be conflated.



## Reading the codes

These labels describe the source or the editor's classification. None certifies scientific truth. A proof status records what evidence was reported. A relation records how to navigate the collection. Follow the locator to check assumptions against the pinned original, whose line numbers may differ from the reading copy.

### kind

| Code | Meaning |
|---|---|
| `adverse_finding` | A recorded limitation, failure mode or negative observation. |
| `adverse_result` | A stated negative conclusion under the specified model. |
| `argument_reference` | A pointer to a line of reasoning in a source. |
| `computational_evidence` | A computation, test or numerical example offered as evidence. |
| `conceptual_boundary` | A distinction that limits how a concept can be used. |
| `conditional_framework` | A framework that depends on explicit assumptions. |
| `conditional_principle` | A general principle asserted only under stated conditions. |
| `conditional_result` | A result that applies only when its hypotheses hold. |
| `context_reference` | Background needed to interpret a source or claim. |
| `counterexample` | An example that defeats a broader claim. |
| `editorial_reference` | A navigation entry added by the crosswalk editors. |
| `evidence_boundary` | A limit on what the available evidence establishes. |
| `external_reference` | A reference to material outside the core collection. |
| `foundation_reference` | A source or premise used as a starting point. |
| `illustration` | An example illustrating behavior without establishing generality. |
| `normative_boundary` | An ethical, rights or governance constraint on interpretation. |
| `open_question` | A question retained without a settled answer. |
| `open_research` | An unresolved topic or research task. |
| `pillar_reference` | A pointer to one of the investigation's organizing pillars. |
| `question_reference` | A link to a question record whose status must be checked separately. |
| `research_direction` | A possible avenue for investigation. |
| `research_proposal` | A proposed study or method awaiting evaluation. |
| `result` | A result as stated by the source, subject to its original scope. |
| `review_gate` | A review requirement before a stronger claim may be made. |
| `synthesis_statement` | A statement bringing together conclusions from several parts. |
| `unresolved_source_reference` | A source reference whose identity or support is unresolved. |

### status

| Code | Meaning |
|---|---|
| `conjecture` | A proposed claim that remains unproved. |
| `editorial_reference` | An editorial pointer for navigation. |
| `editorial_reference_pending_review` | An editorial pointer still awaiting review. |
| `external_reference_metadata_verified` | Bibliographic information checked without evaluating the work's conclusions. |
| `inherited_status_not_reopened` | The earlier status is carried forward without fresh assessment. |
| `interpretive_synthesis` | An interpretation assembled from multiple source statements. |
| `open` | The matter remains unresolved. |
| `reference_only` | Included to identify a reference only. |
| `reported_conditional_result` | The source reports a result conditional on named assumptions. |
| `reported_not_publicly_reproduced` | Reported evidence has not been reproduced in the public record. |
| `reported_numerical_evidence` | A source reports numerical observations or calculations. |
| `reported_proof_sketch` | An argument outline is reported and may omit details. |
| `research_direction` | A proposed line of inquiry. |
| `source_reported_adverse` | The source reports a negative finding or limitation. |
| `source_reported_conditional` | The source presents a conditional conclusion. Same substantive meaning as reported_conditional_result. |
| `statement_not_in_public_release` | The statement itself is absent from the public edition. |

### proof_status

| Code | Meaning |
|---|---|
| `conjecture` | No proof is claimed for the conjecture. |
| `exact_finite_computation` | The source reports an exact computation for a finite case. |
| `exact_finite_construction` | The source provides a construction for a specified finite case. |
| `exact_recurrence` | The source gives an exact recurrence within its model. |
| `not independently verified` | Independent verification has not been established. |
| `not_applicable` | The record calls for no proof assessment. |
| `not_in_public_release` | Proof material is absent from the public release. |
| `numerical_sweep_reproduced_in_source` | The source reports repeating a numerical parameter sweep. |
| `open` | The proof question remains open. |
| `reported_private_computation` | A computation is reported in private materials. |
| `reported_private_pilot` | An exploratory trial is recorded privately. |
| `source_argument_not_newly_verified` | The source supplies reasoning that was not newly verified here. |
| `written_argument` | A written argument is present. |
| `written_argument_private_dependency` | The written argument depends on private material. |
| `written_argument_with_attainment_sketch` | A written argument includes only a sketch of how a bound is attained. |
| `written_proof_ai_checked` | A written proof received AI checks. Qualified human verification remains separate. |

### evidence_basis

| Code | Meaning |
|---|---|
| `editorial_interpretive` | An editor inferred the relationship by interpreting source material. |
| `editorial_split` | An editor divided a combined source entry into distinct links. |
| `review_positioning` | The link positions a result for review or comparison. |
| `source_crosswalk_full` | The link follows the full source crosswalk within its declared scope. |
| `source_crosswalk_selected` | The link comes from selected crosswalk entries. Coverage is partial. |
| `source_stated` | The source states the relationship directly. |


A locator such as L549-L551 covers both endpoints of the interval in the pinned source. Section links distinguish containment from qualification. The manifest pin must be retained separately. The validator also checks fixed content digests, but replacing both verifier and trusted pin defeats a local self-check.

The public_candidate field records selection for inclusion. It does not authorize distribution. The release.json file records approval status.
