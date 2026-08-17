# Evidence bundles

Evidence is stored by harness and run:

```text
evidence/<harness-slug>/<run-id>/manifest.json
```

A run manifest should bind the harness version, model, fixture revision,
toolset, permissions, environment, budget, timestamps, outcome, trace
locations, and checksums. The initial scaffold does not include experimental
results.

