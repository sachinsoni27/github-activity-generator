#!/usr/bin/env python3
"""
Daily GitHub Activity Generator
Runs via GitHub Actions cron — no human needed.
Username: sachinsoni27
Email: sachinsoniofficial2003@gmail.com
"""

import os
import random
import subprocess
from datetime import datetime, timedelta

REPO_DIR = os.getcwd()
ACTIVITY_LOG = "activity.log"

COMMIT_MESSAGES = [
    "Update documentation",
    "Fix typo in README",
    "Refactor helper functions",
    "Add error handling",
    "Improve performance",
    "Update dependencies",
    "Clean up code",
    "Add tests",
    "Minor improvements",
    "Code cleanup",
    "Fix formatting",
    "Small refactor",
    "Patch update",
    "Optimize queries",
    "Fix edge case",
    "Add comments",
    "Update config",
    "Bump version",
]

def should_commit_today():
    now = datetime.now()
    weekday = now.weekday()
    day = now.day

    # Weekends: 20% chance
    if weekday >= 5:
        prob = 0.20
    else:
        prob = 0.55

    # Guaranteed commit every 3 days
    if day % 3 == 0:
        prob = 0.90

    return random.random() < prob

def get_commit_count():
    roll = random.random()
    if roll < 0.25:
        return 1
    elif roll < 0.50:
        return 2
    elif roll < 0.70:
        return 3
    elif roll < 0.85:
        return random.randint(4, 6)
    else:
        return random.randint(7, 15)

def create_commit(date_str, message):
    hour = random.randint(8, 23)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    timestamp = f"{date_str}T{hour:02d}:{minute:02d}:{second:02d}"

    with open(ACTIVITY_LOG, "a") as f:
        f.write(f"{timestamp}\n")

    subprocess.run(["git", "add", ACTIVITY_LOG],
                  cwd=REPO_DIR, capture_output=True)

    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = timestamp
    env["GIT_COMMITTER_DATE"] = timestamp

    result = subprocess.run(
        ["git", "commit", "-m", f"{message} - {date_str}"],
        cwd=REPO_DIR, env=env, capture_output=True, text=True
    )
    return result.returncode == 0

def main():
    print("=== Daily GitHub Activity Generator ===")
    print(f"User: sachinsoni27")

    # Configure git identity (required in GitHub Actions CI)
    subprocess.run(["git", "config", "user.name", "sachinsoni27"],
                  cwd=REPO_DIR, capture_output=True)
    subprocess.run(["git", "config", "user.email", "sachinsoniofficail2003@gmail.com"],
                  cwd=REPO_DIR, capture_output=True)

    # Ensure activity.log exists
    if not os.path.exists(ACTIVITY_LOG):
        open(ACTIVITY_LOG, "w").close()

    if not should_commit_today():
        print("⏭️  Skipping — no activity scheduled for today.")
        return

    count = get_commit_count()
    print(f"📝 Creating {count} commit(s)...")

    today = datetime.now().strftime("%Y-%m-%d")

    # Mix: mostly today, some random past days for backfill
    for i in range(count):
        if i < int(count * 0.7):
            date_str = today
        else:
            past = datetime.now() - timedelta(days=random.randint(1, 90))
            date_str = past.strftime("%Y-%m-%d")

        msg = random.choice(COMMIT_MESSAGES)
        success = create_commit(date_str, msg)
        if success:
            print(f"  ✓ {date_str}: {msg}")

    # Push
    result = subprocess.run(
        ["git", "push", "origin", "main"],
        cwd=REPO_DIR, capture_output=True, text=True
    )
    if result.returncode == 0:
        print("✅ Pushed successfully! Contributions updated.")
    else:
        print(f"⚠️  Push result: {result.stderr.strip()}")

if __name__ == "__main__":
    main()
