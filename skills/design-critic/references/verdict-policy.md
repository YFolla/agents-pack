# Verdict Policy

- `pass`: the user-facing slice is coherent enough to continue forward
- `blocked`: the slice is directionally right but has serious gaps that should be fixed before the loop proceeds
- `fail`: the current direction is weak enough that the builder should rethink the implementation or design direction

Always include specific findings and retest notes.
