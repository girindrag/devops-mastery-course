# Track 5: GitHub Actions (Days 21–25)

Workflows live inside `.github/workflows/*.yml` in a Git repository.

## Workflow Anatomy
```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: python -m unittest discover -s tests -v
```

## Security Best Practices
- Set minimal `permissions:` (`contents: read`).
- Never hardcode tokens; reference `${{ secrets.MY_SECRET }}`.
- Pin third-party actions to full commit SHAs in production repos.
