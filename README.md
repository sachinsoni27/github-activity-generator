# GitHub Activity Generator

Automatically generates commits every day to keep my contribution graph active.

🤖 Runs via GitHub Actions cron — zero maintenance needed.

## How it works

- A Python script creates commits with custom timestamps
- GitHub Actions triggers it daily at 12:30 UTC
- Commits are pushed automatically with realistic patterns
- Some days are skipped (weekends, random rest days)
- Sometimes fills past dates too for a denser graph

## Stats

- **User:** [sachinsoni27](https://github.com/sachinsoni27)
- **Frequency:** 1–15 commits on active days
- **Automation:** Fully hands-free via GitHub Actions

> Built for personal profile aesthetics. Activity ≠ real productivity.

## Setup Instructions

### Step 1: Backfill (One-Time)

To instantly fill your graph with a year of activity:

```bash
python3 backfill.py
git push origin main --force
```

**⚠️ Warning:** This rewrites git history. Only do this on a personal repo!

### Step 2: Enable Daily Automation

The GitHub Actions workflow is already set up. Just:

1. Go to your repository: https://github.com/sachinsoni27/github-activity-generator
2. Click **Actions** tab
3. Enable workflows if prompted
4. The workflow will run automatically at **12:30 UTC** every day

To test manually:
- Click **Daily Activity Generator** workflow
- Click **Run workflow** → **Run workflow**

### Step 3: Verify

Check your contribution graph at https://github.com/sachinsoni27

## File Reference

| File | Purpose |
|---|---|
| `backfill.py` | Run once locally to fill 365 days of history |
| `daily.py` | Runs via GitHub Actions — creates 1–15 commits daily |
| `.github/workflows/daily-activity.yml` | Cron schedule — triggers daily.py at 12:30 UTC |
| `README.md` | This file |

## Timezone Adjustment (Optional)

You're in India (IST = UTC+5:30). Adjust the cron time if needed:

| Time | Cron Expression | IST Equivalent |
|---|---|---|
| 12:30 UTC | `30 12 * * *` | 6:00 PM IST |
| 04:30 UTC | `30 4 * * *` | 10:00 AM IST |
| 07:00 UTC | `0 7 * * *` | 12:30 PM IST |

The commit timestamps are randomized between 8:00–23:00 regardless of when the Action runs.

## Summary

After setup: ✅ **Zero human intervention needed**

GitHub Actions runs it every day automatically. Your contribution graph will stay green forever.

## Disclaimer

For personal profile aesthetics only. GitHub activity ≠ real productivity.
