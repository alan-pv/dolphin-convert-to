#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Removes "Convert To" (also run by Dolphin when you uninstall it from the KDE Store).
set -u
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
rm -f "$HOME/.local/bin/dolphin-convert-to" \
      "$DATA"/kio/servicemenus/dolphin-convert-to-*.desktop \
      "$DATA/icons/hicolor/scalable/apps/dolphin-convert-to-pdf.svg"
rm -rf "$DATA/dolphin-convert-to"
command -v kbuildsycoca6 >/dev/null && kbuildsycoca6 >/dev/null 2>&1 || true
echo "Convert To removed."
