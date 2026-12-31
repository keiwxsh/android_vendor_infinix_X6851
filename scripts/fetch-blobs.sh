#!/usr/bin/env bash
# Unduh dan ekstrak blob proprietary X6851 dari GitHub Release ke repo ini.
# Usage: scripts/fetch-blobs.sh [tag]
set -euo pipefail
cd "$(dirname "$0")/.."
TAG="${1:-blobs-16.3.0.160}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
command -v zstd >/dev/null 2>&1 || { echo "zstd tidak ditemukan. Install zstd dulu." >&2; exit 1; }
gh release download "$TAG" --pattern 'blobs-160.tar.zst.part-*' --pattern 'SHA256SUMS' --dir "$TMP"
(cd "$TMP" && sha256sum -c SHA256SUMS)
cat "$TMP"/blobs-160.tar.zst.part-* | zstd -dc | tar -xf - -C .
test -d proprietary/vendor && test -d proprietary/odm
echo "Blob X6851 siap di $(pwd)/proprietary"
