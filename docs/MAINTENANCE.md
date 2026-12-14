# Atlas research maintenance

## MICA versions

| Version | Governs |
| --- | --- |
| Atlas MICA package `1.0.0` | The selected Atlas memory, its playbook, and the working scope described here. The package version is recorded in the [archive](../memory/mica_archive.json). |
| `mica_spec 0.2.9` | The invocation contract declared by [mica.yaml](../mica.yaml). |
| Flamehaven-MICA `3.3.1` | The reference tools for checking and emitting the selected context. [MICA release source](https://github.com/flamehaven01/Flamehaven-MICA/tree/v3.3.1) |

Update the package version when its selected context or operating procedure
changes. Use the repository history for the corresponding diff. The MICA
manifest chooses context. The Codex scheduler owns the recurring run and its
activation state. [Session playbook](../memory/mica_playbook.md)

## Standing audit

1. Resolve the README invocation and read the manifest-selected archive and
   playbook. Inspect the working tree and start with the
   [roadmap checklist](ROADMAP.md#next-research-question). Follow its evidence
   links and consult the [research principles](RESEARCH_PRINCIPLES.md) when
   adopting an external proof or calculation.
2. Compare current documentation with pinned sources and dated evidence.
   Check paths, versions, digests, exact hypotheses, and the scope of any
   reported execution. Run the relevant portable or Lean check when the
   pinned inputs are available. Record the command and observed result.
3. Correct directly verifiable links, labels, or metadata in Atlas when the
   correction fits the evidence and preserves existing edits. Put proposed
   mathematical changes and conflicts with working edits in the audit record
   for review. Keep published release records attached to their commits.
4. For each material finding, record the evidence and mark it `ACCEPT`,
   `AMBER`, or `REJECT`. Record the next precise action for open findings.
   Save each dated run under `outputs/maintenance/` and add significant
   checked research results to the [research log](RESEARCH_LOG.md).

The standing scope covers Atlas audit records and bounded documentation
corrections. Publication, evidence admission, and dependent repository
changes remain separate decisions.

## Keeping documentation and code together

Use the [documentation index](README.md) for a repository-wide audit. For a
change that affects a result or replay, inspect the relevant source, test, and
receipt together. Update the owning research note and the public checklist in
the same change when their conclusions or status change. The optional local
`docs/internal/ROADMAP.md` holds execution choices. It points to the public
checklist for completion status.

Run `python -E -S -B tools/verify_baseline.py` for the portable checks.
The receipt-binding test in [the regression suite](../tests/test_replay.py)
compares saved Lean evidence with the current source bytes and checked-in lock.
Use the applicable [focused verifier](README.md#code-and-replay) for a fresh
formal execution. When a replay is blocked, record the reason beside its last
successful receipt. Review changed Markdown links before publishing and keep
released writing and historical receipts at their recorded versions.

## Documentation custody

Keep the maintained Atlas roadmap, research decisions, checklists, and evidence
notes under this D: checkout's `docs/` tree. Use repository-relative links
among those documents. When a chat attachment or a temporary file on C: holds
essential material, preserve the relevant content in an appropriate `docs/`
subdirectory before relying on it as a durable reference. Use the existing
evidence locations for large source bundles and raw execution artifacts, and
record their location and digest in the corresponding research note.

## Research closure

- **Geometric trace.** Resolve the trace transfer in Step III after the
  [fixed-cutoff operator obstruction](masullo/S_LOCAL_STEP_III_FIXED_CUTOFF.md#the-spatial-mask-can-leave-the-level).
  Track any remaining moving-window estimate as its own obligation.
- **Rational exterior zeros.** State the target independently and apply the
  compact edition’s proof of Dirichlet nonvanishing in a shared pinned Lean
  environment. Preserve the declaration, axiom output, and replay evidence.
- Check closure against the current roadmap and dated evidence. A remaining
  assumption or import gap stays visible as an open obligation. Record the
  final scope and recommend pausing the standing audit once the roadmap’s
  objectives have been closed and reviewed.

[Current proof obligations](ROADMAP.md#next-research-question) ·
[Proof composition record](masullo/RH_PROOF_COMPOSITION_REPLAY.md)

## Software deposits

Check the question in the release title, the creators in .zenodo.json and the changes since the preceding tag in the release body before publishing. For v0.5.0 the GitHub integration imported the release text without a separate changelog. Check the public author, affiliation, version, ZIP checksum and related works after each deposit. The v0.5.0 GitHub archive uses concept DOI 10.5281/zenodo.25177237. The earlier manual archive has a different parent. Link the previous version explicitly when needed. Never duplicate the deposit to repair metadata.
