#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Installs Convert To for the current user (no root needed).
#   ./install.sh                 install or update
#   ./install.sh --no-pdf2docx   skip the optional pdf2docx download (PDF → Word then uses LibreOffice)
# Dolphin's "Download New Services" (KDE Store) runs this script too.
set -eu
cd "$(dirname "$(readlink -f "$0")")"

BIN_DIR="$HOME/.local/bin"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
MENU_DIR="$DATA/kio/servicemenus"
ICON_DIR="$DATA/icons/hicolor/scalable/apps"
APP_DATA="$DATA/dolphin-convert-to"
BIN="$BIN_DIR/dolphin-convert-to"

# pdf2docx and the PyMuPDF line it is tested with (PyMuPDF 2.x pulls in ~100 MB more)
PDF2DOCX_REQS=("pdf2docx==0.5.13" "PyMuPDF>=1.24,<1.27")

case "$BIN" in
  *[\"\`\$\\]*) echo "✘ Your home folder path contains \" \` \$ or \\, which .desktop files cannot use." >&2; exit 1 ;;
esac

echo "Installing Convert To $(sed -n 's/^VERSION=//p' bin/dolphin-convert-to)…"
mkdir -p "$BIN_DIR" "$MENU_DIR" "$ICON_DIR" "$APP_DATA"
install -m 755 bin/dolphin-convert-to "$BIN"
install -m 644 icons/dolphin-convert-to-pdf.svg "$ICON_DIR/"

rm -f "$MENU_DIR"/dolphin-convert-to-*.desktop   # menus from a previous version
shopt -u patsub_replacement 2>/dev/null || true   # bash ≥ 5.2: "&" in a replacement means the match
for f in servicemenus/*.desktop; do
  dest="$MENU_DIR/$(basename "$f")"
  # Absolute, quoted path: the Plasma session's PATH does not always include ~/.local/bin
  while IFS= read -r line || [ -n "$line" ]; do
    printf '%s\n' "${line//@BIN@/\"$BIN\"}"
  done < "$f" > "$dest"
  chmod 755 "$dest"   # Plasma 6 only runs executable service menus from the home folder
done
command -v kbuildsycoca6 >/dev/null && kbuildsycoca6 >/dev/null 2>&1 || true
echo "✔ Menus installed in $MENU_DIR"

# Optional: pdf2docx (much better PDF → Word than LibreOffice) in its own virtualenv
venv_ok() { "$APP_DATA/venv/bin/python" -c 'import pdf2docx' >/dev/null 2>&1; }
if [ "${1:-}" != "--no-pdf2docx" ] && ! venv_ok; then
  if ! command -v python3 >/dev/null; then
    echo "⚠ python3 not found; PDF → Word will use LibreOffice."
  else
    echo "Installing pdf2docx for PDF → Word (optional, about 350 MB)…"
    rm -rf "$APP_DATA/venv"   # also repairs a venv broken by a Python upgrade
    if python3 -m venv "$APP_DATA/venv" &&
       "$APP_DATA/venv/bin/pip" install -q --disable-pip-version-check --only-binary=:all: "${PDF2DOCX_REQS[@]}" &&
       venv_ok; then
      echo "✔ pdf2docx installed"
    else
      rm -rf "$APP_DATA/venv"
      echo "⚠ Could not install pdf2docx; PDF → Word will use LibreOffice."
      echo "  On Debian/Ubuntu you may need: sudo apt install python3-venv — then run this installer again."
    fi
  fi
fi

# Programs used by the conversions (only needed for the conversions you use)
missing=0
check() {  # check <command> <what for> <apt> <dnf> <pacman> <zypper>
  if command -v "$1" >/dev/null; then echo "✔ $1"; return; fi
  missing=1
  echo "⚠ $1 not found — needed for $2. Install it with one of:"
  echo "    sudo apt install $3  |  sudo dnf install $4  |  sudo pacman -S $5  |  sudo zypper install $6"
}
check soffice "documents, spreadsheets and presentations" libreoffice libreoffice libreoffice-fresh libreoffice
if command -v magick >/dev/null || command -v convert >/dev/null; then echo "✔ ImageMagick"
else check magick "images" imagemagick ImageMagick imagemagick ImageMagick; fi
check ffmpeg "video and audio" ffmpeg "ffmpeg (RPM Fusion)" ffmpeg "ffmpeg (Packman)"
check pdftoppm "PDF to text or images, and merging images into a PDF" poppler-utils poppler-utils poppler poppler-tools
check notify-send "notifications" libnotify-bin libnotify libnotify libnotify-tools
if command -v ffmpeg >/dev/null && ! ffmpeg -hide_banner -encoders 2>/dev/null | grep -q -E ' lib(x|open)h264 '; then
  echo "⚠ Your FFmpeg has no H.264 encoder, so MP4 output will not work."
  echo "    Fedora: install ffmpeg from RPM Fusion · openSUSE: from Packman"
fi

echo
echo "Done. Restart Dolphin, then right-click a file → Convert to."
[ $missing = 0 ] || echo "Conversions that need a missing program will tell you when you use them."
