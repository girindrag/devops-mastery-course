#!/usr/bin/env bash
# Track 4 Exercise (Day 20): Safe Local Git Sandbox Lab
# Creates a temporary Git repository, makes commits, branches, and cleans up.
set -euo pipefail

REPO_DIR="$(mktemp -d)"
trap 'rm -rf "$REPO_DIR"' EXIT

cd "$REPO_DIR"
git init -b main >/dev/null
git config user.name "DevOps Learner"
git config user.email "learner@example.local"

echo "# Lab Repo" > README.md
git add README.md
git commit -m "Initial commit" >/dev/null

# Worked example: create feature branch and add a file
git switch -c feat/hello >/dev/null
echo "echo hi" > hello.sh
git add hello.sh
git commit -m "Add hello script" >/dev/null

# TODO: Switch back to `main`, merge `feat/hello`, and print `git log --oneline --graph`
git log --oneline --graph --all
