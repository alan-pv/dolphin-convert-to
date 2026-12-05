#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Builds dist/dolphin-convert-to-<version>.tar.gz to upload to the KDE Store.
set -eu
cd "$(dirname "$(readlink -f "$0")")"
v=$(sed -n 's/^VERSION=//p' bin/dolphin-convert-to)
python3 tools/gen-servicemenus.py >/dev/null
mkdir -p dist; n="dolphin-convert-to-$v"
# Reproducible archive: fixed owner, order and dates
tar --transform "s#^#$n/#" --owner=0 --group=0 --numeric-owner --sort=name \
    --mtime="@$(git log -1 --format=%ct 2>/dev/null || date +%s)" -czf "dist/$n.tar.gz" \
  bin icons servicemenus tools install.sh uninstall.sh LICENSE README.md CHANGELOG.md
echo "dist/$n.tar.gz"
