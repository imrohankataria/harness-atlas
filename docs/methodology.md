# Methodology

Harness Atlas evaluates the layer around an AI model rather than treating the
model and harness as one opaque product.

## Controlled comparison contract

When comparing harnesses, hold constant where technically possible:

- model and model parameters
- task and starting state
- available tools and tool contracts
- filesystem, network, and approval permissions
- token, time, and monetary budgets
- success checks and evidence capture

Any variance must be recorded in the run manifest and reflected in the
interpretation.

## Minimum run evidence

- immutable run identifier
- harness and dependency versions
- fixture revision
- configuration with secrets removed
- start and end timestamps
- exit status and output completeness
- normalized action trace
- deterministic checks and their results
- cost and latency when available
- failures, retries, interventions, and recovery outcome
- artifact checksums

## Interpretation

Harness Atlas publishes dimensional findings instead of forcing every system
into a single score. A harness can be appropriate for one operating context
and inappropriate for another.

