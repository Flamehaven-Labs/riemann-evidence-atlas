# Atlas research principles

## Fix the mathematical target

State the conclusion and its hypotheses independently of any candidate proof.
Pin the source declaration and identify the estimate, identity, hypothesis, or
dependency that stands between it and the target. Record what would resolve
that question. A proof, a counterexample, and a certified computation can each
answer a different part of the investigation.

For theorem reuse, inspect the types, definitions, and exceptional cases on
both sides. An application-derived result type checks compatibility with that
application. An independently written target checks the claim Atlas intended to
establish. Record source revision, Lean and Mathlib pins, exact declaration,
axiom output, and replay command with the result.
[Current conditional application](masullo/RH_PROOF_COMPOSITION_REPLAY.md)

## Preferred Lean source for proof reuse

As of 2026-12-03, start new RH and Dirichlet-GRH proof reuse from
`lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`, edition
`grh-compact`. Its checked endpoints cover the same five propositions as the
original development. The local intake has the full upstream source archive
under `sources/resources/grh-lean-72fead10/`, with an archive digest and
comparison against the upstream Git tree. Use the original archive when
tracing the original proof and its dependencies.
[Pinned compact edition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact) ·
[Independent audit](https://math.mit.edu/~drew/shortgrh/)

For rational exterior zeros, the compact declaration
`LFunction_ne_zero_of_half_lt_re` supplies the candidate proof
`New.grh` of `DirichletLNonvanishingRightOfHalf`. The source body of that
proposition matches the preserved archive after whitespace normalization,
including the exceptional-point guard. The compact project pins Lean 4.35.0
and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. The current Masullo
replay pins Lean 4.36.0. Resolve the imports and check the proposition in a
shared environment before applying the actual proof term. State the
exterior-zero target explicitly with the norm-section, test-function
vanishing, and positive strip-width hypotheses and the zero-sum conclusion.
The shared-environment composition remains open.
[Compact declaration](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L8) ·
[Current replay and import record](masullo/RH_PROOF_COMPOSITION_REPLAY.md)

The MICA archive points sessions to this decision. Use the
[roadmap](ROADMAP.md) for priorities and the [research log](RESEARCH_LOG.md)
for dated progress and evidence.
