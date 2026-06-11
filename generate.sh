#!/bin/bash

# GitHub Activity Generator
# Generates commits with custom dates to fill your contribution graph

YEAR="2025"
REPO_DIR=$(pwd)

echo "=== GitHub Activity Generator ==="
echo "Target Year: $YEAR"
echo "Repo: $REPO_DIR"
echo ""

# Configuration: define the activity pattern
# Each entry: "date" "commits"
ACTIVITY_PATTERN=(
    # Heavy weeks (5-8 commits)
    "2025-01-06 7"
    "2025-01-13 6"
    "2025-02-03 8"
    "2025-02-10 5"
    "2025-03-03 7"
    "2025-03-10 6"
    "2025-04-07 8"
    "2025-04-14 5"
    "2025-05-05 7"
    "2025-05-12 6"
    # Medium weeks (3-4 commits)
    "2025-01-20 4"
    "2025-01-27 3"
    "2025-02-17 4"
    "2025-02-24 3"
    "2025-03-17 4"
    "2025-03-24 3"
    "2025-03-31 4"
    "2025-04-21 3"
    "2025-04-28 4"
    "2025-05-19 3"
    "2025-05-26 4"
    # Light weeks (1-2 commits)
    "2025-06-02 2"
    "2025-06-09 1"
    "2025-06-16 2"
    "2025-06-23 1"
    "2025-06-30 2"
    "2025-07-07 1"
)

# Random commit messages
MESSAGES=(
    "Update documentation"
    "Fix typo in README"
    "Refactor helper functions"
    "Add error handling"
    "Improve performance"
    "Update dependencies"
    "Clean up code"
    "Add input validation"
    "Optimize queries"
    "Fix edge case"
    "Bump version"
    "Update config"
    "Add tests"
    "Minor improvements"
    "Code cleanup"
)

total_commits=0

for entry in "${ACTIVITY_PATTERN[@]}"; do
    read -r DATE COMMIT_COUNT <<< "$entry"

    for ((i=0; i<COMMIT_COUNT; i++)); do
        # Generate a random time within the day (9 AM - 5 PM)
        HOUR=$(( RANDOM % 8 + 9 ))
        MINUTE=$(( RANDOM % 60 ))
        SECOND=$(( RANDOM % 60 ))
        TIMESTAMP="${DATE}T${HOUR}:${MINUTE}:${SECOND}"

        # Pick a random message
        MSG=${MESSAGES[$RANDOM % ${#MESSAGES[@]}]}

        # Make a trivial change (update a file)
        echo "$(date) - $TIMESTAMP" >> activity.log

        # Stage and commit with custom dates
        git add activity.log
        GIT_AUTHOR_DATE="$TIMESTAMP" GIT_COMMITTER_DATE="$TIMESTAMP" \
            git commit -m "$MSG - $DATE"

        ((total_commits++))
    done
done

echo ""
echo "=== Done! ==="
echo "Total commits created: $total_commits"
echo "Now run: git push origin main --force"
