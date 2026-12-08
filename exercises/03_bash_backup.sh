#!/usr/bin/env bash
# Track 3 Exercise (Day 15): Safe Bash Backup Script with --dry-run
# Usage: bash exercises/03_bash_backup.sh [--dry-run] <source_dir> <dest_dir>
set -euo pipefail

DRY_RUN=0
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=1
  shift
fi

SRC_DIR="${1:-}"
DEST_DIR="${2:-}"

if [[ -z "$SRC_DIR" || -z "$DEST_DIR" ]]; then
  echo "Usage: $0 [--dry-run] <source_dir> <dest_dir>" >&2
  exit 2
fi

if [[ ! -d "$SRC_DIR" ]]; then
  echo "Source directory not found: $SRC_DIR" >&2
  exit 1
fi

ARCHIVE_NAME="backup-$(date +%Y%m%d-%H%M%S).tar.gz"
TARGET_PATH="${DEST_DIR}/${ARCHIVE_NAME}"

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "[DRY-RUN] Would create $TARGET_PATH from $SRC_DIR"
  exit 0
fi

# TODO: Ensure DEST_DIR exists (`mkdir -p "$DEST_DIR"`) and create the archive with `tar -czf`
echo "TODO: implement archive creation to $TARGET_PATH"
