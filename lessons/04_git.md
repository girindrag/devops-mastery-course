# Track 4: Git (Days 16–20)

## Daily Core Workflow
```sh
git status                  # what changed?
git diff                    # exact line-by-line changes
git add -p                  # stage changes chunk by chunk
git commit -m "Add health check script"
git log --oneline --graph -n 10
```

## Branches & Safe Undos
```sh
git switch -c feat/net-check   # create and switch to a new branch
git switch main                # go back to main
git merge feat/net-check       # merge branch
git restore file.sh            # discard unstaged edits in working tree
```

## Good Habits
- Never commit `.env`, API keys, `.venv/`, or multi-GB `.mp4` files (use `.gitignore`).
- Keep commits small, focused, and easy to revert (`git revert <sha>`).
