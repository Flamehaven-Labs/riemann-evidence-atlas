# Riemann Evidence Atlas v0.5.1 — Cutoff Lab and paper sources

Explore [two cutoff paths](https://flamehaven-labs.github.io/riemann-evidence-atlas/) and [follow a term into Lean](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html). [Paper 03](https://doi.org/10.5281/zenodo.25203585) now ships with its TeX, proof guide, checksums and verification scripts alongside the PDF and offline reader.

The [paper index](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/v0.5.1/docs/papers) connects all three publications. The mathematical results, paper versions and v0.5.0 evidence pins are unchanged.

**Cite this release** · [10.5281/zenodo.25222850](https://doi.org/10.5281/zenodo.25222850) · [Download the software ZIP](https://zenodo.org/records/25222850/files/riemann-evidence-atlas-v0.5.1.zip?download=1)

Archive SHA-256 · `9df5d9a7e1fe7710a077a6de5888d64f70bc8a77b92fc64d42ef9e66113be304`

[Software archive, all versions](https://doi.org/10.5281/zenodo.24997195) · [Fixed-cutoff baseline v0.5.0](https://doi.org/10.5281/zenodo.25177575)

## Archiving a software update

The [series DOI](https://doi.org/10.5281/zenodo.24997195) follows the latest published software. Cite the version DOI for exact reproduction.

The native Zenodo release webhook is disabled. Keep it off to avoid parallel deposits. Store a token with deposit:write and deposit:actions as ZENODO_TOKEN in the zenodo environment. Limit that environment to main and trusted version tags.

After CI passes on main, push a fresh vMAJOR.MINOR.PATCH tag matching pyproject.toml and docs/RELEASE_Vx.y.z.md. The first heading after the dash and the first paragraph supply the new history entry. The workflow preserves the latest published title and description. It archives the tagged commit and publishes a new version in series 24997195. Ordinary commits and paper releases do not trigger it.

For v0.5.1 or a retry, select Archive Atlas software, Run workflow, **main**, then enter the tag. Leave publish off for a dry run. Never rerun the original v0.5.1 tag workflow, which predates the metadata fix. Inspect any outstanding draft before retrying. Check the resulting DOI and archive checksum against the run log.
