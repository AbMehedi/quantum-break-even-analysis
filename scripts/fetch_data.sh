#!/usr/bin/env bash
# Download the Goings et al. P450 deposit (Zenodo 5941130, CC-BY-4.0), verify and unpack it.
set -euo pipefail
cd "$(dirname "$0")/.."
dest=data/raw
file=$dest/p450_for_zenodo.tar.gz
md5=6e4f658c596f75fd11c1db6941585853
mkdir -p "$dest"
check() { echo "$md5  $file" | md5sum --check --status; }
if [ ! -f "$file" ] || ! check; then
  curl -fL --retry 3 -o "$file.part" \
    https://zenodo.org/api/records/5941130/files/p450_for_zenodo.tar.gz/content
  mv "$file.part" "$file"
  check || { echo "Checksum mismatch: $file" >&2; exit 1; }
fi
tar xzf "$file" -C "$dest" --no-same-owner
echo "P450 data ready in $dest/p450_for_zenodo"
