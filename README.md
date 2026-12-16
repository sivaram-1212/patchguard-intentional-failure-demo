# PatchGuard Intentional Failure Demo

A tiny Python repository for exercising PatchGuard's GitHub Actions failure detection and repair flow.

## Intentional bug

`app/calculator.py` adds one extra to every result. The included test expects `add(2, 2)` to return `4`, so the GitHub Actions workflow fails on purpose. A repair should remove the extra `+ 1` and make the workflow pass.

## Run locally

```bash
python -m unittest discover -s tests -v
```

The test is expected to fail until the intentional bug is fixed.
