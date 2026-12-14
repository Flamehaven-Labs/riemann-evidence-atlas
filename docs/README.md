# Atlas documentation index

[Archived software v0.5.0](https://doi.org/10.5281/zenodo.25177238) · [Companion note 1.0](mathematical-notes/cutoff-paths/proof-guide.md)

The post-release note proves a uniform profile estimate and shows why the limit fails to be uniform near equal growth. It uses the archived inputs and ships separately from the software ZIP. The weighted trace limit remains open.

[v0.5.0](RELEASE_V0.5.0.md) covers the fixed comparison. Sharper bounds on the remaining global modes are needed. Keep the compressed trace separate.

Start with the [roadmap checklist](ROADMAP.md#next-research-question). It owns
the current research status. The [research log](RESEARCH_LOG.md) records dated
results and the [research principles](RESEARCH_PRINCIPLES.md) explain when to
accept a proof, a counterexample, or a certified calculation.

The [v0.4.1 release notes](RELEASE_V0.4.1.md) cover Paper 01 and its
refined cutoff certificate. The [v0.4.0 notes](RELEASE_V0.4.0.md) describe
the preceding research checkpoint and execution records.

## Research and evidence

| Topic | Source of record |
| --- | --- |
| Step III geometric trace | [Fixed-cutoff comparison](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md), [weighted quotient construction](masullo/S_LOCAL_WEIGHTED_QUOTIENT.md), and [negative results](masullo/NEGATIVE_RESULT_REGISTER.md) |
| Signed Euler limit | [Reflected branch certificates](masullo/S_LOCAL_REFLECTED_BRANCH.md), [projected numerator reduction](masullo/S_LOCAL_SPECTRAL_REMAINDER.md), and [leftmost singularity analysis](masullo/S_LOCAL_LEFTMOST_SINGULARITY.md) |
| Rational exterior zeros | [Conditional replay and compact proof source](masullo/RH_PROOF_COMPOSITION_REPLAY.md) and [archived execution evidence](evidence/rational-exterior/) |
| Spectral and local arithmetic work | [Masullo research index](masullo/README.md), [radial spectral trace](masullo/GLOBAL_CHARACTER_TRACE.md), and [prime-2 character comparison](masullo/P2_CHARACTER_COMPARISON.md) |
| Fixed Landau tails | [First exact enclosure](P3_LANDAU_TAIL.md) and [second exact enclosure](LANDAU_SECOND_CASE.md) |
| Original proof dependencies | [Proof dependency pilot](PROOF_DEPENDENCY_PILOT.md) and [source inventory](evidence/source-index/sources.json) |
| NSRW cross-check | [Arithmetic provenance, original inputs, and negative control](evidence/nsrw/README.md) |

## Code and replay

| Check | Code and record |
| --- | --- |
| Portable baseline and source-byte binding | [Runner](../tools/verify_baseline.py), [regression tests](../tests/test_replay.py), and [baseline evidence](evidence/baseline/) |
| Lean checks in the current workflow | [Workflow](../.github/workflows/checks.yml), [model verifier](../tools/verify_model_proofs.py), and [pinned Mathlib lock](../formal/landau/lake-manifest.json) |
| Additional Windows and Colab proof records | Use the tool and receipt linked from the relevant research note, such as [Mellin translation](masullo/MELLIN_TRANSLATION.md#replay) or [fixed-character trace](masullo/FIXED_CHARACTER_TRACE.md). The portable suite checks saved bindings. Fresh Lean and Colab execution have their own records. |
| Working with the documentation | [Maintenance guide](MAINTENANCE.md#keeping-documentation-and-code-together). The local planning file, when available, is `docs/internal/ROADMAP.md`. |

## Dated records and writing

- The [research papers index](papers/README.md) links the cutoff manuscript,
  its LaTeX source, quantitative replay, and the plan for versioned publication.

- The [P0–P3 patch sequence](PATCH_SEQUENCE_P0_P3.md), [independent audit](P0_P3_INDEPENDENT_AUDIT_2026-11-23.md),
  and [local validation](LOCAL_VALIDATION_2026-11-23.md) describe earlier checkpoints.
- The [v0.3.0 release notes](RELEASE_V0.3.0.md) and [After the Proof](writing/after-the-proof/README.md)
  describe the released snapshot. See the [research case study](RESEARCH_CASE_STUDY.md)
  for a current reader-facing summary.
- The [engineering report](ENGINEERING_RESEARCH_REPORT.md) and
  [cross-repository specification](CROSS_REPO_WORKFLOW_AND_VERIFICATION_SPEC.md)
  preserve the broader research proposals. Check the roadmap before treating
  any proposed experiment as current.
