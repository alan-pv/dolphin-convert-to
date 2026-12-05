<img src="previews/logo.png" alt="" width="96" align="right">

# Convert To

**Convert files from Dolphin's right-click menu** — documents, spreadsheets, presentations,
PDFs, images, video and audio, all in one *Convert to* submenu for KDE Plasma 6.

![Convert To in action: the options for a PDF, several images, a video and an audio file](previews/demo.gif)

- **PDF → Word** (.docx) with editable, flowing text, plus PDF → text and PDF → images.
- **Office documents** → PDF, and between Microsoft Office and LibreOffice formats.
- **Images** → PNG, JPG, WebP, PDF or ICO, and **merge several images into one PDF**.
- **Video** → MP4, MKV, WebM, animated GIF, or extract the audio as MP3.
- **Audio** → MP3, OGG, WAV, FLAC or M4A.
- Only sensible options: never "convert to the same format", and with several files
  selected only the formats they have in common.
- Batch conversion, desktop notifications, and **never overwrites** a file
  (`name.ext`, then `name (1).ext`, …).
- Installs for your user only, no root. English and Spanish.

## Supported conversions

| Right-click on | Convert to |
|---|---|
| PDF | Word (.docx), Text (.txt), PNG or JPG (one image per page; several pages go in a new folder) |
| Word, ODT, RTF | PDF, Word (.docx), LibreOffice Writer (.odt), Text (.txt) |
| Excel, ODS, CSV | PDF, Excel (.xlsx), LibreOffice Calc (.ods), CSV |
| PowerPoint, ODP | PDF, PowerPoint (.pptx), LibreOffice Impress (.odp) |
| PNG, JPG, WebP, BMP, TIFF, GIF, JXL, SVG, ICO | PDF, PNG, JPG, WebP, Icon (.ico) · 2+ images: Merge into one PDF |
| Video | MP4, MKV, WebM, Animated GIF, MP3 (audio only) |
| Audio | MP3, OGG (Opus), WAV, FLAC, M4A (AAC) |

## Screenshots

| PDF | Images (several selected) |
|---|---|
| ![Convert to menu on a PDF](previews/menu-pdf.png) | ![Convert to menu on three images, with Merge into one PDF](previews/menu-merge-images.png) |
| **Video** | **Several file types at once** |
| ![Convert to menu on a video](previews/menu-video.png) | ![A Word and an Excel file selected: only PDF is offered](previews/menu-multiple-files.png) |
| **Audio** | **Notification when done** |
| ![Convert to menu on an MP3: OGG, WAV, FLAC and M4A](previews/menu-audio.png) | ![Notification: 1 file converted to FLAC](previews/notification.png) |

## Requirements

- KDE Plasma 6 / Dolphin (KDE Frameworks 6).
- The programs for the conversions you want to use. If one is missing, the menu tells
  you which package to install.

| Used for | Debian / Ubuntu | Fedora | Arch | openSUSE |
|---|---|---|---|---|
| Documents, spreadsheets, presentations | `libreoffice` | `libreoffice` | `libreoffice-fresh` | `libreoffice` |
| Images | `imagemagick` | `ImageMagick` | `imagemagick` | `ImageMagick` |
| Video and audio | `ffmpeg` | `ffmpeg` from [RPM Fusion](https://rpmfusion.org)¹ | `ffmpeg` | `ffmpeg` from Packman¹ |
| PDF → text / images, merging images | `poppler-utils` | `poppler-utils` | `poppler` | `poppler-tools` |
| Notifications | `libnotify-bin` | `libnotify` | `libnotify` | `libnotify-tools` |

¹ The default `ffmpeg-free` (Fedora) and openSUSE builds have no H.264 encoder, which MP4
output needs. Everything else works with them.

On Debian, Ubuntu and KDE neon, ImageMagick's default security policy does not allow creating
PDFs. Install `img2pdf` (`sudo apt install img2pdf`) for Image → PDF and Merge into one PDF.

**PDF → Word** uses [pdf2docx](https://github.com/ArtifexSoftware/pdf2docx), which the
installer sets up in its own virtualenv (`~/.local/share/dolphin-convert-to/venv`). It needs
`python3` (and `python3-venv` on Debian/Ubuntu) and downloads about 350 MB once. Without it,
PDF → Word falls back to LibreOffice, which produces text boxes instead of flowing text.
Updating from the KDE Store reinstalls it, so the download happens again.

## Installation

### From Dolphin (recommended)

1. Open Dolphin → *Configure Dolphin…* → **Context Menu**.
2. Click **Download New Services…**, search for **Convert To** and click **Install**.

Or get it from the [KDE Store page](https://store.kde.org/p/2383523).

### From a release

Download `dolphin-convert-to-<version>.tar.gz` from the
[latest release](https://github.com/alan-pv/dolphin-convert-to/releases/latest) and run:

```sh
servicemenuinstaller install dolphin-convert-to-*.tar.gz
```

### From source

```sh
git clone https://github.com/alan-pv/dolphin-convert-to.git
cd dolphin-convert-to
./install.sh                 # add --no-pdf2docx to skip the PDF → Word helper
```

Then restart Dolphin. The installer copies:

- `~/.local/bin/dolphin-convert-to` — the converter script
- `~/.local/share/kio/servicemenus/dolphin-convert-to-*.desktop` — the menu entries
- `~/.local/share/icons/hicolor/scalable/apps/dolphin-convert-to-pdf.svg` — an icon

## Uninstallation

- From Dolphin: *Configure Dolphin… → Context Menu → Download New Services…* → **Uninstall**.
- From the source folder: `./uninstall.sh`

## Usage

Right-click one or more files → **Convert to** → pick a format. The new file appears next
to the original once it is complete (it is written to a hidden temporary file until then),
and a notification tells you when it is done. Video conversions re-encode
the file, so long videos take a while.

You can also use it from a terminal (`~/.local/bin` must be in your `PATH`):

```sh
dolphin-convert-to pdf report.docx slides.pptx
dolphin-convert-to pdf-merge scan-1.jpg scan-2.jpg
dolphin-convert-to --help
```

### Conversion settings

| Output | Settings |
|---|---|
| MP4 | H.264 (CRF 22) + AAC 160 kb/s, `faststart` for web playback |
| MKV | Lossless remux when possible (MP4 subtitles become SRT), otherwise H.264 + AAC |
| WebM | VP9 (CRF 32) + Opus 128 kb/s |
| GIF | 12 fps, at most 640 px wide, optimized palette |
| MP3 / OGG / M4A | LAME VBR ~190 kb/s / Opus 128 kb/s / AAC 192 kb/s |
| PDF → PNG / JPG | 150 DPI; one page next to the PDF, several pages in a new `name (pages)` folder |
| Image → JPG | Transparency becomes white; animated or multi-page images use the first frame |
| Image → PDF | 150 DPI, one page per image |
| WAV | 16-bit, or 24-bit when the source has more than 16 bits |
| ICO | 16 to 256 px sizes in one file |

## Limitations

- PDF → Word works best on PDFs that contain text. Scanned PDFs need OCR first, and complex
  layouts (bulleted lists, multi-column pages) may not convert perfectly.
- Selecting files of different kinds (e.g. a PDF and a video) shows only the options they share.
- Local folders only: the menu is not shown in remote folders (sftp, smb, MTP…), because the
  result would be written to a temporary copy.
- Spreadsheet → CSV exports only the first sheet.
- HEIC, AVIF and camera RAW images are not supported yet.

## How it works

Each output format is a small [Dolphin service menu](https://develop.kde.org/docs/apps/dolphin/service-menus/)
(`servicemenus/`) that lists the file types it accepts and excludes its own type. Dolphin
merges them into a single *Convert to* submenu. All of them call one Bash script
(`bin/dolphin-convert-to`) that runs LibreOffice, ImageMagick, FFmpeg, Poppler or pdf2docx.

To change the menu, edit the table in `tools/gen-servicemenus.py` and run it.

## Contributing

Bug reports and pull requests are welcome. When reporting a failed conversion, include
the output of running the same conversion from a terminal.

## License

[GPL-3.0-or-later](LICENSE)
