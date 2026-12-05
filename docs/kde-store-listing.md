# KDE Store listing

Published at https://store.kde.org/p/2383523. Text used for the listing (not part of the package).

- **Category:** Dolphin Service Menus (pick the Plasma 6 one if the store shows separate categories)
- **Title:** Convert To
- **License:** GPLv3
- **Source / homepage:** https://github.com/alan-pv/dolphin-convert-to
- **File:** `dolphin-convert-to-<version>.tar.gz` from the GitHub release (or `./make-package.sh`)
- **Logo:** `previews/logo.png` (256×256; source `icons/dolphin-convert-to.svg`)
- **Images:** `previews/menu-pdf.png`, `menu-merge-images.png`, `menu-multiple-files.png`,
  `menu-video.png`, `menu-audio.png`, `notification.png` (the store allows several; the first one is the cover)
- **Tags:** convert, converter, file converter, pdf, pdf to word, docx, office, libreoffice,
  image, imagemagick, video, audio, ffmpeg, mp3, mp4, webp, dolphin, servicemenu, plasma6

## Summary (one line)

Right-click → Convert to: documents, PDF to Word, images, video and audio in one menu.

## Description

Convert files without leaving Dolphin. Right-click one or more files → **Convert to** →
pick a format. Only sensible options appear for the selected files.

- PDF → Word (.docx, editable text), text, or one image per page
- Word, ODT, RTF → PDF, DOCX, ODT, TXT
- Excel, ODS, CSV → PDF, XLSX, ODS, CSV
- PowerPoint, ODP → PDF, PPTX, ODP
- Images → PNG, JPG, WebP, PDF, ICO, or merge several images into one PDF
- Video → MP4, MKV, WebM, animated GIF, MP3
- Audio → MP3, OGG, WAV, FLAC, M4A

Converts several files at once, never overwrites anything (adds " (1)"), shows a
notification when done, and tells you which package to install if a program is missing.
Installs for your user only, no root. English and Spanish.

**Requirements:** LibreOffice, ImageMagick, FFmpeg and poppler-utils (only for the
conversions you use). PDF → Word uses pdf2docx, which the installer sets up automatically.

Bugs and suggestions: https://github.com/alan-pv/dolphin-convert-to/issues

## Changelog field

1.0.0 — First release.
