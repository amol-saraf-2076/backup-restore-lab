# Backup restore verification

Verify recovered file contents against a known manifest in a temporary directory.

## Run locally

Use Python 3.11 or newer with the standard library. The sample uses synthetic data.

    python restore.py
    python -m unittest -v

## Sample output

```text
{"verified_files": 2}
```

## Exercise

Two files should match. Edit a disposable copy of orders.csv without changing manifest.json and rerun. Verification should stop before copying.

## Operational notes

Use only trusted, static directory snapshots and keep a separately protected reference manifest. The exercise verifies file bytes and paths. Application consistency, permissions and database recovery require separate checks. Temporary recovered files are cleaned up automatically.
