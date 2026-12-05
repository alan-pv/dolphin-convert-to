# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project follows [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-05

First public release.

- "Convert to" submenu in Dolphin's right-click menu for documents, spreadsheets,
  presentations, PDFs, images, video and audio.
- Only sensible options are shown: never to the same format, and with several files
  selected only the formats they have in common. Local folders only.
- PDF → Word with pdf2docx (installed into its own virtualenv), with a LibreOffice fallback.
- PDF → images (one image per page; several pages go in a new folder), images → one merged
  PDF (uses img2pdf where ImageMagick's policy forbids writing PDF).
- Results never overwrite anything and appear only when complete; temporary files are
  always cleaned up.
- Notifications when a conversion finishes, and a clear message when a program is missing.
- English and Spanish menu entries and messages.
- `install.sh` / `uninstall.sh` for per-user installation, also used by Dolphin's
  "Download New Services".

[1.0.0]: https://github.com/alan-pv/dolphin-convert-to/releases/tag/v1.0.0
