<p align="center"><img src="docs/assets/brand/logo.svg" width="88" height="88" alt="PayTelltale logo"></p>

# PayTelltale — Payment fraud detection research

<p align="center"><img src="docs/assets/brand/banner.svg" width="100%" alt="PayTelltale: Read payment patterns. Respect the unknowns. Temporal features, Delayed feedback, Review capacity. Offline research components."></p>

[![Implementation checks](https://github.com/vishwanathmuthuraman/Transaction-Fraud-Lab/actions/workflows/implementation.yml/badge.svg?branch=main)](https://github.com/vishwanathmuthuraman/Transaction-Fraud-Lab/actions/workflows/implementation.yml)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square)](pyproject.toml)
[![Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-68b89b?style=flat-square)](LICENSE)
[![Documentation integrity](https://github.com/vishwanathmuthuraman/Transaction-Fraud-Lab/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/vishwanathmuthuraman/Transaction-Fraud-Lab/actions/workflows/docs.yml)
[![Branch coverage: at least 85%, enforced in CI](https://img.shields.io/badge/branch_coverage-%E2%89%A585%25_enforced-2ea44f?style=flat-square)](https://github.com/vishwanathmuthuraman/Transaction-Fraud-Lab/actions/workflows/implementation.yml)
[![Cite this software](https://img.shields.io/badge/cite-CITATION.cff-4c6ef5?style=flat-square)](CITATION.cff)
[![ORCID 0009-0001-1155-8929](https://img.shields.io/badge/ORCID-0009--0001--1155--8929-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0001-1155-8929)

[Quick start](#run-the-initial-implementation) · [Implemented scope](docs/IMPLEMENTATION.md) · [Architecture](docs/02-architecture.md) · [Evaluation](docs/04-evaluation.md) · [Contribute](CONTRIBUTING.md)

---

**An evidence-first research plan for ranking suspicious payments under delayed feedback and limited reviewer capacity.**

A payment may look unusual and still be legitimate. This project asks whether a model can find more simulated fraudulent payments without overwhelming reviewers or treating ordinary customer behavior as wrongdoing.

| Status | Evidence available today |
| --- | --- |
| Design | Requirements, architecture, public milestones and evaluation protocol |
| Examples | Original synthetic cases and expected behavior specifications |
| Validation | 54 executed component/CLI tests plus separate documentation integrity checks |
| Implementation | Payment features, label eligibility, bounded queue, seeded generator and chronological audit; trained model and benchmark pending |
| Distribution | Curated public research; Apache-2.0 for original repository material |

This is the public research project previously called **Transaction Fraud Lab**. The repository URL, Python package and CLI commands remain unchanged.

## Run the initial implementation

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run these commands from this repository. The runtime is pinned to Python 3.12.13; dependencies are pinned in `uv.lock`.

```sh
uv sync --locked
uv run --locked fraud-lab features examples/ordinary-history.case.json
uv run --locked pytest
```

The CLI prints JSON. `validate` checks the same input contract; invalid or unsupported input returns exit code 2 with a JSON error on stderr. Successful inspection returns exit code 0.

**Initial verification:** 36 behavioral/CLI tests, Ruff checks, and an installed wheel executed outside the checkout. The [original verification record](reports/initial-implementation/verification.json) and [captured demo output](reports/initial-implementation/demo-1.json) retain that historical evidence.

**Current checks (25 December 2026):** 54 tests and Ruff checks pass. CI repeats them on every change, tests the installed wheel, and fails if branch coverage drops below 85%. The suite includes eight regressions for chronological membership, organization scope and label timing. The [seeded generator](src/transaction_fraud_lab/synthetic.py) returns payment, label and pattern-audit tables separately. Its Python functions support chronological splits and a validated availability audit; there is no generator CLI yet. See [implemented behavior and limits](docs/IMPLEMENTATION.md). No trained model or empirical fraud benchmark is claimed.

## The research question

Can **time-correct behavioral and local transaction-graph features** improve fraud recall at a fixed review capacity, when feedback arrives late and payment behavior changes? Compare them against transparent rules, logistic regression and a tabular tree model, including hard legitimate cases and unseen entities.

This is a proposed experiment, not an established new algorithm. A carefully measured negative answer remains useful.

```mermaid
flowchart LR
  A[Synthetic payments] --> B[Evidence available at decision time]
  B --> C[Rules and model baselines]
  C --> D[Bounded review queue]
  D --> E[Evidence and uncertainty]
  F[Delayed labels] --> G[Separate evaluation process]
  E --> G
```

## What makes the work worth inspecting

- **No time travel:** future transactions, late labels and future graph edges cannot improve historical predictions.
- **Operational metrics:** recall and precision at a fixed review budget, false alerts, calibration and modeled cost; accuracy alone does not pass.
- **Hard negatives:** payroll bursts, first-time customers and shared merchants must challenge simplistic fraud rules.
- **Honest evidence:** each flagged payment carries the observations used, their timestamps and reasons to doubt the finding.
- **Reproducibility:** frozen splits, generator settings, seeds, hashes, model versions and actual run manifests.

## Start here

[Reading guide](START-HERE.md) · [Engineering policy](ENGINEERING.md) · [Requirements](docs/01-product-requirements.md) · [Public milestones](docs/03-build-plan.md) · [Evaluation](docs/04-evaluation.md)

Initial Python feature, queue, seeded generation and chronological audit components are implemented. The complete training/evaluation pipeline remains planned. Rust is an optional future inference component only if measurements justify it. There is no live-payment integration, autonomous payment blocking or allegation generation.

## Run the documentation checks

These commands validate this blueprint; they do not train or test a fraud model.

```sh
uv sync --locked
uv run --locked python scripts/validate_blueprint.py
uv run --locked python scripts/check_public_docs.py
```

See [source rationale](docs/06-sources-and-design-rationale.md) for the primary research and institutional reports that informed the plan. They do not endorse this project. See [publication boundary](docs/08-publication.md) before making any files public.

## Public package

This edition includes original synthetic examples, contracts, evaluation methods, source rationale and public milestones. Internal task schedules and effort estimates are maintained outside the repository. Initial component source and verification are included; trained algorithm results remain pending. Original code, documentation and synthetic fixtures are licensed under Apache-2.0; see LICENSE and NOTICE. Third-party material retains its own terms.

Maintained by [Vishwanath Muthuraman](https://github.com/vishwanathmuthuraman). [Contribution guidance](CONTRIBUTING.md) explains how to propose a synthetic case or challenge a design assumption.

## Project records

| File | Use |
|---|---|
| [CITATION.cff](CITATION.cff) | How to cite this software. |
| [CHANGELOG.md](CHANGELOG.md) | Dated history of changes. |
| [SECURITY.md](SECURITY.md) | How to report a vulnerability privately. |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Expected conduct in issues and pull requests. |

## License

Original repository material is licensed under [Apache-2.0](LICENSE). See [licensing and attribution](docs/09-licensing.md) for scope, third-party material and distribution requirements.
