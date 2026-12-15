# Riemann Evidence Atlas v0.5.1 — Cutoff Lab and paper sources

Explore [two cutoff paths](https://flamehaven-labs.github.io/riemann-evidence-atlas/) and [follow a term into Lean](https://flamehaven-labs.github.io/riemann-evidence-atlas/lab.html). [Paper 03](https://doi.org/10.5281/zenodo.25203585) now ships with its TeX, proof guide, checksums and verification scripts alongside the PDF and offline reader.

The [paper index](https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/v0.5.1/docs/papers) connects all three publications. The mathematical results, paper versions and v0.5.0 evidence pins are unchanged.

[Software archive, all versions](https://doi.org/10.5281/zenodo.24997195) · [Fixed-cutoff baseline v0.5.0](https://doi.org/10.5281/zenodo.25177575)

## Archiving a software update

The [series DOI](https://doi.org/10.5281/zenodo.24997195) follows the latest published software. Cite the version DOI for exact reproduction.

Before enabling publication, turn off the separate native Zenodo release integration for this repository to prevent a duplicate series. Restrict the GitHub environment named `zenodo` to trusted release tags and store a Zenodo token with deposit write and publish scopes as its `ZENODO_TOKEN` secret. Never commit the token.

After CI passes, push a version tag matching pyproject.toml and docs/RELEASE_Vx.y.z.md. Archive Atlas software runs on tags only. Without the secret it checks the public series and creates a local archive without depositing it. To retry after setup, run that workflow on the same tag. Inspect any outstanding draft first. The workflow stops on a wrong series, existing version, unexpected files or checksum mismatch. Confirm the issued DOI in the log and on Zenodo. The publication step has not yet been tested against a live deposit.
