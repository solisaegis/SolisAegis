# Dependency graph (claims as reviewed)

Arrows read "is used by". Square brackets give the classical tool. `*` marks a new result from this review.

```
[Finite bilinear minimax] ──► I-G (comparison) ──► Supplement S.1* (exclusion = restricted replacement)
        │                         └──► S.2* (computation invariance) ◄── [Blackwell 1953 / data processing]
        ├──► I-L  L/2 <= r <= L/(1+L) ──► SC-1-ENV (upper endpoint)
        ├──► SCE-3 (common gap = min TV to hull) ──► SC-2 ◄── [Farkas]
        └──► T9* testing-zonotope invariant ──► VII-INV (refined)

[Discounted one-shot deviation] ──► SCE-1 ──► SCE-2 ◄── [Gale 1957] ──► SCE-2b
                                     │          └──► T7* two-sided cuts ◄── [Hoffman 1960]
                                     ├──► SC-1-RHO ──► T1* hockey-stick fixed point ◄── [Dinkelbach]
                                     │        ├──► SC-1-ENV ──► T2* sharp constants ──► T3* cap envelope
                                     │        ├──► T4* patience limits
                                     │        └──► SC-1-EXP ◄── URC-2 ◄── [Chernoff/types]
                                     │                 └──► T5* joint (n,beta) law ◄── [Hoeffding/Blahut; LLN]
                                     │                 └──► T6* heterogeneous rate ◄── [Stein converse; Hoeffding test]
                                     ├──► SC-3 ◄── [Charnes–Cooper] ──► T8c* gap-normalized LP
                                     │        └── T8a* obstruction (both discounts and deviation laws heterogeneous; linear projections of convex sets)
                                     ├──► SC-4 ◄── [Bellman; HJS 1996]
                                     └──► T10* re-entry / renegotiation

[Bellman contraction] ──► II-R renewal law ──► S.7* (exit turns K2 into K1)
ROR-2 / FL-6 / FL-7 / UC-6 ──► S.4* timing; interpretive-layer braking conditions
```

Minimal hypotheses for each node are listed in `Claude_claim_ledger.csv`. The interpretive layer depends on the formal results but adds nothing to them; no arrow points from it back into the mathematics.

T3 → T3-Z (endpoint construction). T5 → T5-W (positive variance) and T5-Z (degenerate variance). See Current_corrections.csv.
