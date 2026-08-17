# Harness Atlas

> An evidence-backed, reproducible field guide to agent harnesses.

Harness Atlas is an open Forward Deploy project for understanding the control
planes around AI agents: context, tools, permissions, memory, recovery,
observability, evaluation, cost, and enterprise controls.

This repository is not a popularity ranking or a collection of vendor feature
claims. It is designed to make harness selection inspectable and
decision-useful.

## Status

The repository is in its initial scaffold phase. The schema, evidence policy,
fixture contract, validation tooling, and contribution path are established;
catalog entries and reproducible comparison runs will follow.

## Principles

- No ranking without a reproducible run.
- No claim without a source and an explicit evidence status.
- No "best harness" without naming the operating context.
- Models, fixtures, permissions, tools, and budgets must be controlled when
  harnesses are compared.
- Failures, incomplete runs, and recovery attempts are evidence.
- A single aggregate score must not hide material trade-offs.

## Evidence statuses

Every material claim is labeled as one of:

- `verified` — independently checked against a dated artifact or run.
- `vendor-claimed` — stated by the project or vendor but not independently
  reproduced here.
- `community-reported` — supported by a third-party report with provenance.
- `unknown` — insufficient evidence.

See [the claim policy](docs/claim-policy.md) for the admission rules.

## Repository map

```text
data/harnesses/              Canonical HarnessCard records
schema/                      Machine-readable schema
examples/                    Valid examples for contributors
fixtures/                    Controlled comparison fixture contracts
evidence/                    Run manifests, traces, and proof bundles
docs/                        Methodology, taxonomy, and roadmap
scripts/                     Deterministic validation tools
tests/                       Validator tests
```

## Validate the catalog

The validator uses only the Python standard library:

```bash
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -v
```

## Add a harness

1. Copy [`examples/harness-card.example.json`](examples/harness-card.example.json).
2. Replace placeholders with sourced facts.
3. Put the card in `data/harnesses/<slug>.json`.
4. Attach evidence instead of upgrading claims by assertion.
5. Run the validator and tests.
6. Open a pull request using the repository template.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full contribution contract.

## What this will answer

- Which harness fits a particular operating environment?
- Which controls are implemented, claimed, missing, or unknown?
- How do harnesses differ when the model and task are held constant?
- What happens when tools fail, context fills, approval is denied, or a run is
  interrupted?
- What evidence would an engineering leader need before adoption?

## Project identity

Harness Atlas is maintained by [Rohan Kataria](https://rohankataria.com) as an
open project of **Forward Deploy**.

## License

[MIT](LICENSE)

