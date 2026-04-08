# Review Routing

After a coherent build checkpoint:

- route to `design-critic` if `design` is in `review_modes`
- otherwise route to `qa-evaluator` if `qa` is in `review_modes`
- otherwise route to `handoff-writer`

If a reviewer returns `blocked` or `fail`, route back to `implementation-builder`.
