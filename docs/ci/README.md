# Optional GitHub Actions checks

The [workflow template](validate.yml) runs source validation, embedded JavaScript syntax checks and distribution packaging with read-only repository permissions. It does not require project secrets or backend access.

To enable it, copy `docs/ci/validate.yml` to `.github/workflows/validate.yml` and commit that file using a GitHub connection permitted to manage workflows. In GitHub, check the **Actions** tab for results.

Until enabled, run the equivalent checks locally:

```sh
python scripts/validate.py --require-node
python scripts/package.py
```
