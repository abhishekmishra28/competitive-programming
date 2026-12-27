# Codeforces Progress Automation

This automation syncs public Codeforces profile, submission, and contest data into the `progress/` folder.


# Competitive Programming Journey

My journey towards becoming a 1700+ rated Codeforces programmer.

<!-- CODEFORCES:START -->

Dashboard will automatically appear here.

<!-- CODEFORCES:END -->


## Files generated

- `progress/problems.csv` — problems found in the retrieved submission history, with rating, tags, verdicts, attempts, and dates.
- `progress/contests.csv` — contest participation and rating changes.
- `progress/dashboard.md` — rating summary, solved count, and tag breakdown.

## Setup

1. Copy `scripts/sync_codeforces.py` and `.github/workflows/update-progress.yml` into the root of your CP repository.
2. Confirm the `CF_HANDLE` value in the workflow is `abhishekmishra028`.
3. Push both files to the `main` branch (or `master`, if that is your default branch).
4. On GitHub, open **Actions** and make sure Actions are enabled.
5. Run **Update Codeforces Progress** once using **Run workflow**, or wait for the daily run.

The workflow also runs after pushes that do not only change files under `progress/`.

## Run locally

From the repository root:

```bash
# Windows CMD
set CF_HANDLE=abhishekmishra028
python scripts/sync_codeforces.py

# PowerShell
$env:CF_HANDLE = "abhishekmishra028"
python scripts/sync_codeforces.py
```

No third-party Python packages are required.

## Notes

- Uses the public Codeforces API; no password, API key, or account authorization is required.
- A problem is counted as solved if at least one retrieved submission has verdict `OK`.
- The script requests up to 100,000 recent submissions. If the account has more than that, older submissions may not be included.
- Dates are UTC.
- The script does not create or move C++ solution files; keep your source files in your chosen rating folders.
- Generated progress files are committed automatically by GitHub Actions.
