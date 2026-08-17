# Contributing

Harness Atlas welcomes corrections, new HarnessCards, fixtures, and
reproducible evidence. Inclusion is based on provenance and decision value,
not project popularity.

## Before opening a pull request

- Use one canonical HarnessCard per project.
- Link to primary sources whenever possible.
- Keep vendor statements labeled `vendor-claimed` until independently
  reproduced.
- Do not submit secrets, private customer data, private model outputs, or
  evidence you do not have permission to publish.
- Record the date on which time-sensitive evidence was checked.
- Preserve failed and partial outcomes when they materially affect the result.

## HarnessCard changes

Copy `examples/harness-card.example.json`, then run:

```bash
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -v
```

The filename must match the card's `slug`.

## Evidence changes

Evidence belongs under:

```text
evidence/<harness-slug>/<run-id>/
```

Every run directory must include a `manifest.json`. Large, generated, or
sensitive artifacts should not be committed before their storage and privacy
implications have been reviewed.

## Editorial review

Maintainers may ask for a weaker evidence status, narrower wording, an updated
source, or a reproducible fixture before merging a claim.

