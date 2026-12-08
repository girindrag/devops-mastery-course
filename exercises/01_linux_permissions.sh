#!/usr/bin/env bash
# Track 1 Exercise (Day 3): Linux/Unix Permissions & Inspection Lab
# Run: bash exercises/01_linux_permissions.sh
set -euo pipefail

WORK_DIR="$(mktemp -d)"
trap 'rm -rf "$WORK_DIR"' EXIT

echo "Sandbox directory: $WORK_DIR"
printf '#!/usr/bin/env bash\necho "hello from script"\n' > "$WORK_DIR/hello.sh"
printf 'SECRET=demo\n' > "$WORK_DIR/secret.env"

# Worked example: make hello.sh executable (755)
chmod 755 "$WORK_DIR/hello.sh"
"$WORK_DIR/hello.sh"

# TODO: Lock down secret.env to owner read/write only (600) and print permissions with `ls -l`:
# chmod 600 "$WORK_DIR/secret.env"
ls -la "$WORK_DIR"
