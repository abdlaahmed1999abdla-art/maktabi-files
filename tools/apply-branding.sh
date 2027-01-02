#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 /path/to/LibreOffice/core" >&2
    exit 2
fi

repo_root="$(cd -- "$(dirname -- "$0")/.." && pwd)"
source_tree="$1"
expected_commit="$(cat "$repo_root/UPSTREAM_COMMIT")"

if [[ ! -e "$source_tree/.git" ]]; then
    echo "Not a Git checkout: $source_tree" >&2
    exit 2
fi

actual_commit="$(git -C "$source_tree" rev-parse HEAD)"
if [[ "$actual_commit" != "$expected_commit" ]]; then
    echo "Expected LibreOffice/core at $expected_commit; found $actual_commit." >&2
    echo "Check out the pinned revision before applying this patch." >&2
    exit 1
fi

if ! git -C "$source_tree" diff --quiet || ! git -C "$source_tree" diff --cached --quiet; then
    echo "The LibreOffice checkout has local changes; refusing to apply the patch." >&2
    exit 1
fi

patch_file="$repo_root/patches/maktabi-files.patch"
git -C "$source_tree" apply --check "$patch_file"
git -C "$source_tree" apply "$patch_file"
echo "Maktabi Files branding patch applied."
