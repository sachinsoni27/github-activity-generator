#!/usr/bin/env python3

"""
GitHub Activity Generator
Generates realistic commit patterns to fill your contribution graph.
"""

import os
import random
import subprocess
from datetime import datetime, timedelta

YEAR = 2025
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
    "Fix formatting",
    "Add type hints",
    "Update comments",
]

def generate_activity_pattern(year):
    """Generate a realistic-looking contribution pattern."""
    start = datetime(year, 1, 1)
    end = datetime(year, 12, 31)
    days = (end - start).days + 1

    pattern = {}

    for day_offset in range(days):
        current = start + timedelta(days=day_offset)
        weekday = current.weekday()
        week_num = day_offset // 7
        month = current.month

        # Weekends get fewer commits (realistic)
        if weekday >= 5:
            base_probability = 0.08
        else:
            base_probability = 0.25

        # Some weeks are "heavy" (like a busy period)
        if week_num % 4 == 0:
            base_probability *= 2.5
        elif week_num % 7 == 0:
            base_probability *= 0.3  # Vacation weeks

        # Seasonal variation: more active in certain months
        if month in [3, 4, 9, 10]:
            base_probability *= 1.3
        elif month in [7, 8, 12]:
            base_probability *= 0.6

        if random.random() < base_probability:
            # Number of commits for this day
            if base_probability > 0.5:
                num_commits = random.randint(3, 8)
            elif base_probability > 0.2:
                num_commits = random.randint(1, 4)
            else:
                num_commits = random.randint(0, 2)

            if num_commits > 0:
                pattern[current.strftime("%Y-%m-%d")] = num_commits

    return pattern

def create_commits(date_str, count):
    """Create N commits for a given date."""
    for i in range(count):
        hour = random.randint(9, 17)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        timestamp = f"{date_str}T{hour:02d}:{minute:02d}:{second:02d}"

        msg = random.choice(COMMIT_MESSAGES)

        # Make a trivial change
        with open("activity.log", "a") as f:
            f.write(f"{timestamp}\n")

        # Stage
        subprocess.run(["git", "add", "activity.log"],
                      cwd=REPO_DIR, capture_output=True)

        # Commit with custom dates
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = timestamp
        env["GIT_COMMITTER_DATE"] = timestamp

        subprocess.run(
            ["git", "commit", "-m", f"{msg} - {date_str}"],
            cwd=REPO_DIR, env=env, capture_output=True
        )

def main():
    print("=== GitHub Activity Generator ===")
    print(f"Target Year: {YEAR}")
    print(f"Repo: {REPO_DIR}")
    print()

    pattern = generate_activity_pattern(YEAR)

    # Sort dates
    sorted_dates = sorted(pattern.items())

    total = 0
    for date_str, count in sorted_dates:
        print(f"  {date_str}: {count} commits")
        create_commits(date_str, count)
        total += count

    print()
    print(f"=== Done! ===")
    print(f"Total commits created: {total}")
    print(f"Run: git push origin main --force")

if __name__ == "__main__":
    main()
