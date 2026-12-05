#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generates servicemenus/*.desktop from the table below. Run it after editing.

Design (based on how KIO's KFileItemActions builds the menu):
- One .desktop file per *target* format. MimeType lists every type that can be
  converted to it, and ExcludeServiceTypes lists the target's own type, so a
  menu never offers a conversion to the same format.
- A file is shown only if *every* selected file matches it, so mixed selections
  (e.g. a .docx and a .xlsx) still get the targets they have in common (PDF).
- All files share X-KDE-Submenu, which KIO merges into one "Convert to" submenu.
- KIO sorts actions in a submenu by their action key, so keys are numbered to
  keep a stable, logical order.

@BIN@ is replaced by install.sh with the absolute path of the installed script.
"""
from pathlib import Path

PDF = ["application/pdf"]
DOCS = ["application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/vnd.oasis.opendocument.text",
        "application/rtf", "text/rtf"]
SHEETS = ["application/vnd.ms-excel",
          "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
          "application/vnd.oasis.opendocument.spreadsheet",
          "text/csv"]
SLIDES = ["application/vnd.ms-powerpoint",
          "application/vnd.openxmlformats-officedocument.presentationml.presentation",
          "application/vnd.oasis.opendocument.presentation"]
IMAGES = ["image/png", "image/jpeg", "image/webp", "image/bmp", "image/tiff", "image/gif",
          "image/jxl", "image/svg+xml", "image/vnd.microsoft.icon", "image/x-icon"]
VIDEO = ["video/*"]
AUDIO = ["audio/*"]
# Types that match the lists above (directly or by inheritance) but are not supported:
# camera RAW files are subclasses of image/tiff; playlists and MIDI are audio/*.
NOT_IMAGES = ["image/x-dcraw"]
NOT_AUDIO = ["audio/x-mpegurl", "audio/mpegurl", "audio/x-scpls", "audio/x-ms-asx", "audio/midi",
             "audio/x-midi", "audio/prs.sid", "audio/x-iriver-pla", "audio/x-amzxml"]
NOT_VIDEO = ["video/vnd.mpegurl", "video/mlt-playlist"]  # playlists / video editor projects
OGG = ["audio/ogg", "audio/x-vorbis+ogg", "audio/x-opus+ogg", "audio/x-flac+ogg", "audio/x-speex+ogg"]

# key, format passed to the script, English name, Spanish name, icon, source types, excluded types, extra keys
TARGETS = [
    ("01_pdf", "pdf", "PDF (.pdf)", "PDF (.pdf)", "dolphin-convert-to-pdf",
     DOCS + SHEETS + SLIDES + IMAGES, [], {}),
    ("02_pdfmerge", "pdf-merge", "Merge into one PDF (.pdf)", "Unir en un PDF (.pdf)", "dolphin-convert-to-pdf",
     IMAGES, [], {"X-KDE-MinNumberOfUrls": "2"}),
    ("10_docx", "docx", "Word (.docx)", "Word (.docx)", "x-office-document",
     PDF + DOCS, ["application/vnd.openxmlformats-officedocument.wordprocessingml.document"], {}),
    ("11_odt", "odt", "LibreOffice Writer (.odt)", "LibreOffice Writer (.odt)", "x-office-document",
     DOCS, ["application/vnd.oasis.opendocument.text"], {}),
    ("12_txt", "txt", "Text (.txt)", "Texto (.txt)", "text-plain",
     PDF + DOCS, [], {}),
    ("20_xlsx", "xlsx", "Excel (.xlsx)", "Excel (.xlsx)", "x-office-spreadsheet",
     SHEETS, ["application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"], {}),
    ("21_ods", "ods", "LibreOffice Calc (.ods)", "LibreOffice Calc (.ods)", "x-office-spreadsheet",
     SHEETS, ["application/vnd.oasis.opendocument.spreadsheet"], {}),
    ("22_csv", "csv", "CSV (.csv)", "CSV (.csv)", "text-csv",
     SHEETS, ["text/csv"], {}),
    ("30_pptx", "pptx", "PowerPoint (.pptx)", "PowerPoint (.pptx)", "x-office-presentation",
     SLIDES, ["application/vnd.openxmlformats-officedocument.presentationml.presentation"], {}),
    ("31_odp", "odp", "LibreOffice Impress (.odp)", "LibreOffice Impress (.odp)", "x-office-presentation",
     SLIDES, ["application/vnd.oasis.opendocument.presentation"], {}),
    ("40_png", "png", "PNG image (.png)", "Imagen PNG (.png)", "image-png",
     PDF + IMAGES, ["image/png"], {}),
    ("41_jpg", "jpg", "JPG image (.jpg)", "Imagen JPG (.jpg)", "image-jpeg",
     PDF + IMAGES, ["image/jpeg"], {}),
    ("42_webp", "webp", "WebP image (.webp)", "Imagen WebP (.webp)", "image-x-generic",
     IMAGES, ["image/webp"], {}),
    ("43_ico", "ico", "Icon (.ico)", "Ícono (.ico)", "image-x-generic",
     IMAGES, ["image/vnd.microsoft.icon", "image/x-icon"], {}),
    ("50_mp4", "mp4", "MP4 video (.mp4)", "Video MP4 (.mp4)", "video-mp4",
     VIDEO, ["video/mp4"], {}),
    ("51_mkv", "mkv", "MKV video (.mkv)", "Video MKV (.mkv)", "video-x-matroska",
     VIDEO, ["video/x-matroska"], {}),
    ("52_webm", "webm", "WebM video (.webm)", "Video WebM (.webm)", "video-webm",
     VIDEO, ["video/webm"], {}),
    ("53_gif", "gif", "Animated GIF (.gif)", "GIF animado (.gif)", "image-gif",
     VIDEO, [], {}),
    ("60_mp3", "mp3", "MP3 audio (.mp3)", "Audio MP3 (.mp3)", "audio-mpeg",
     VIDEO + AUDIO, ["audio/mpeg"], {}),
    ("61_ogg", "ogg", "OGG audio (.ogg)", "Audio OGG (.ogg)", "audio-x-generic",
     AUDIO, OGG, {}),
    ("62_wav", "wav", "WAV audio (.wav)", "Audio WAV (.wav)", "audio-x-wav",
     AUDIO, ["audio/x-wav", "audio/wav", "audio/vnd.wave"], {}),
    ("63_flac", "flac", "FLAC audio (.flac)", "Audio FLAC (.flac)", "audio-x-flac",
     AUDIO, ["audio/flac", "audio/x-flac"], {}),
    ("64_m4a", "m4a", "M4A audio (.m4a)", "Audio M4A (.m4a)", "audio-mp4",
     AUDIO, ["audio/mp4", "audio/x-m4a"], {}),
]

out_dir = Path(__file__).resolve().parent.parent / "servicemenus"
out_dir.mkdir(exist_ok=True)
for old in out_dir.glob("*.desktop"):
    old.unlink()
for key, fmt, en, es, icon, sources, exclude, extra in TARGETS:
    action = f"convertto-{key}".replace("_", "-")
    lines = [
        "[Desktop Entry]",
        "Type=Service",
        "MimeType=" + ";".join(sources) + ";",
    ]
    if any(t in IMAGES for t in sources):
        exclude = exclude + NOT_IMAGES
    if any(t in AUDIO for t in sources):
        exclude = exclude + NOT_AUDIO
    if any(t in VIDEO for t in sources):
        exclude = exclude + NOT_VIDEO
    if exclude:
        lines.append("ExcludeServiceTypes=" + ",".join(exclude))
    lines += [f"{k}={v}" for k, v in extra.items()]
    lines += [
        f"Actions={action};",
        # Local files only: for remote folders Dolphin would convert a temporary copy
        "X-KDE-Protocols=file,desktop,recentlyused,baloosearch,timeline",
        "X-KDE-Submenu=Convert to",
        "X-KDE-Submenu[es]=Convertir a",
        "",
        f"[Desktop Action {action}]",
        f"Name={en}",
        f"Name[es]={es}",
        f"Icon={icon}",
        f"Exec=@BIN@ {fmt} %F",
        "",
    ]
    path = out_dir / f"dolphin-convert-to-{fmt}.desktop"
    path.write_text("\n".join(lines))
    path.chmod(0o755)
print(f"{len(TARGETS)} service menus written to {out_dir}")
