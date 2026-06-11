# GitHub Activity Generator

A script that generates a beautiful GitHub Contributions Graph for the last year by creating commits with backdated timestamps.

## Usage

```bash
chmod +x generate.sh
./generate.sh
git push origin main --force
```

## How It Works

- Creates commits using `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE` environment variables
- Generates realistic patterns (busy weeks, vacations, weekend lulls)
- Produces 100-400+ commits for a dense contribution graph

## Setup Instructions

### Step 1: Repository Setup

Create a new repository on GitHub (e.g., `github-activity-generator`), then clone it locally:

```bash
git clone https://github.com/yourusername/github-activity-generator.git
cd github-activity-generator
```

### Step 2: Generate the Contributions

**Using Bash:**
```bash
./generate.sh
```

**Using Python:**
```bash
python3 generate.py
```

### Step 3: Push to GitHub

```bash
# IMPORTANT: This overwrites remote history
git push origin main --force
```

⚠️ **Caution:** `--force` overwrites the remote branch. Only use this on a personal activity repo, never on a shared project.

## Customization

Edit the `generate.sh` or `generate.py` script to:

- Change the target year
- Adjust commit frequency
- Modify the activity pattern

### Customization Tips for Different Graph Looks

| Look | Config Change |
|---|---|
| **Dense jungle** | Increase base probability to 0.5+, 5-12 commits/day |
| **Sparse desert** | Decrease base probability to 0.05 |
| **Monday-Friday worker** | Set weekend probability to 0 |
| **Nocturnal hacker** | Shift hours to 22:00-03:00 |
| **Consistent gardener** | 1-3 commits every single day |

## Disclaimer

For personal profile aesthetics only. GitHub activity ≠ real productivity.
