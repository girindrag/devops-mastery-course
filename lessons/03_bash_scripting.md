# Track 3: Bash Scripting (Days 11–15)

*Note: macOS ships GNU bash `3.2` (`/bin/bash`) and `zsh` (`/bin/zsh`). Write portable scripts starting with `#!/usr/bin/env bash` and strict mode.*

## Safe Script Boilerplate
```bash
#!/usr/bin/env bash
set -euo pipefail
# -e: exit on error | -u: error on unset variables | -o pipefail: catch pipe failures
```

## Variables, Quoting & Conditionals
Always double-quote `"$var"` so filenames with spaces don't break!
```bash
target_dir="${1:-.}"
if [[ -d "$target_dir" ]]; then
  echo "Inspecting: $target_dir"
else
  echo "Not a directory: $target_dir" >&2
  exit 1
fi
```

## Loops, Functions & Pipes
```bash
count_lines() {
  local file="$1"
  wc -l < "$file"
}

for f in *.sh; do
  [[ -f "$f" ]] || continue
  echo "$f -> $(count_lines "$f") lines"
done
```
