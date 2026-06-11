#!/usr/bin/env python3
"""
One-time backfill — fills the entire past year with commits.
Username: sachinsoni27
Email: sachinsoniofficail2003@gmail.com
"""

import os
import random
import subprocess
from datetime import datetime, timedelta

REPO_DIR = os.getcwd()

COMMIT_MESSAGES = [
    "Update documentation",
    "Fix typo in README",
    "Refactor helper functions",
    "Add error handling",
    "Improve performance",
    "Update dependencies",
    "Clean up code",
    "Add input validation",
    "Optimize queries",
    "Fix edge case",
    "Bump version",
    "Update config",
    "Add tests",
    "Minor improvements",
    "Code cleanup",
]

def backfill():
    # Set your identity
    subprocess.run(["git", "config", "user.name", "sachinsoni27"],
                  cwd=REPO_DIR, capture_output=True)
    subprocess.run(["git", "config", "user.email", "sachinsoniofficail2003@gmail.com"],
                  cwd=REPO_DIR, capture_output=True)

    start = datetime.now() - timedelta(days=365)
    total = 0

    print("=== Backfilling 365 days of activity ===")
    print(f"User: sachinsoni27 <sachinsoniofficail2003@gmail.com>")
    print(f"Period: {start.strftime('%Y-%m-%d')} → {datetime.now().strftime('%Y-%m-%d')}")
    print()

    for day_offset in range(365):
        current = start + timedelta(days=day_offset)
        date_str = current.strftime("%Y-%m-%d")
        weekday = current.weekday()

        # ~50% of all days get commits
        if random.random() < 0.50:
            # Realistic commit count distribution
            count = random.choices([1, 2, 3, 4, 5, 6, 7],
                                   weights=[25, 25, 20, 15, 8, 5, 2])[0]

            for _ in range(count):
                hour = random.randint(9, 22)
                minute = random.randint(0, 59)
                second = random.randint(0, 59)
                timestamp = f"{date_str}T{hour:02d}:{minute:02d}:{second:02d}"
                msg = random.choice(COMMIT_MESSAGES)

                with open("activity.log", "a") as f:
                    f.write(f"{timestamp}\n")

                subprocess.run(["git", "add", "activity.log"],
                             cwd=REPO_DIR, capture_output=True)
                env = os.environ.copy()
                env["GIT_AUTHOR_DATE"] = timestamp
                env["GIT_COMMITTER_DATE"] = timestamp
                subprocess.run(
                    ["git", "commit", "-m", f"{msg} - {date_str}"],
                    cwd=REPO_DIR, env=env, capture_output=True
                )
                total += 1

        # Progress every 15 days
        if day_offset % 15 == 0:
            print(f"  Progress: {day_offset}/365 days — {total} commits so far")

    print(f"\n✅ Backfill complete!")
    print(f"   Total commits created: {total}")
    print(f"   Now run: git push origin main --force")
    print(f"   ⚠️  Force push is needed because we rewrote git history")

if __name__ == "__main__":
    backfill()
