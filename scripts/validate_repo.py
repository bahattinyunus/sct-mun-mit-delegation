#!/usr/bin/env python3
"""sct-mun-mit-delegation depo bütünlük doğrulayıcısı."""

from __future__ import annotations

import pathlib
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT_EXTENSIONS = {".md", ".html", ".svg", ".yml", ".yaml", ".py"}
EXACT_TEXT_FILES = {"LICENSE", ".gitignore"}


def github_slug(heading: str) -> str:
    """GitHub tarzı basit başlık slug üretimi."""
    s = heading.strip()
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    s = re.sub(r"[\s]+", "-", s.strip())
    return s


def iter_repo_text_files() -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or "__pycache__" in path.parts or "node_modules" in path.parts:
            continue
        if not path.is_file():
            continue
        if path.suffix.lower() in TEXT_EXTENSIONS or path.name in EXACT_TEXT_FILES:
            files.append(path)
    return sorted(files)


def check_encoding(files: list[pathlib.Path], errors: list[str]) -> None:
    mojibake_pat = re.compile(r"Ã[\x80-\xbf]|Ä[\x80-\xbf]|Å[\x80-\xbf]")
    for f in files:
        raw = f.read_bytes()
        rel = f.relative_to(ROOT)
        if raw.startswith((b"\xff\xfe", b"\xfe\xff", b"\xef\xbb\xbf")):
            errors.append(f"[ENCODING] BOM bulundu: {rel}")
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"[ENCODING] Geçersiz UTF-8 ({rel}): {exc}")
            continue
        if "\ufffd" in text:
            errors.append(f"[ENCODING] U+FFFD karakteri bulundu: {rel}")
        if f.name != "validate_repo.py" and mojibake_pat.search(text):
            errors.append(f"[ENCODING] Olası mojibake bulundu: {rel}")


def check_svgs(errors: list[str]) -> int:
    svg_files = sorted((ROOT / "assets").glob("*.svg"))
    for f in svg_files:
        rel = f.relative_to(ROOT)
        try:
            tree = ET.parse(f)
            root = tree.getroot()
            if not root.tag.endswith("svg"):
                errors.append(f"[SVG] Kök etiket svg değil: {rel} ({root.tag})")
        except ET.ParseError as exc:
            errors.append(f"[SVG] XML hatası ({rel}): {exc}")
    return len(svg_files)


def strip_fenced_code(md: str) -> str:
    return re.sub(r"(?ms)^```.*?^```[ \t]*$", "", md)


def check_markdown(errors: list[str]) -> int:
    md_files = [
        f
        for f in iter_repo_text_files()
        if f.suffix.lower() == ".md" and ".github" not in f.parts
    ]
    for f in md_files:
        rel = f.relative_to(ROOT)
        text = f.read_text(encoding="utf-8")

        fences = len(re.findall(r"(?m)^```", text))
        if fences % 2 != 0:
            errors.append(f"[MD] Dengesiz kod çiti ({fences}): {rel}")

        det_open = len(re.findall(r"<details>", text))
        det_close = len(re.findall(r"</details>", text))
        if det_open != det_close:
            errors.append(f"[MD] Dengesiz <details> ({det_open}/{det_close}): {rel}")

        clean = strip_fenced_code(text)
        ids = set(re.findall(r'<a\s+id="([a-z0-9-]+)"\s*></a>', clean))
        for m in re.finditer(r"(?m)^#{1,6}\s+(.+)$", clean):
            ids.add(github_slug(m.group(1)))

        for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", clean):
            target = unquote(m.group(1).strip())
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                slug = target[1:]
                if slug not in ids:
                    errors.append(f"[MD-ANCHOR] Eksik anchor #{slug}: {rel}")
            else:
                file_part = target.split("#", 1)[0]
                resolved = (f.parent / file_part).resolve()
                if not resolved.exists():
                    errors.append(f"[MD-LINK] Kırık göreli link '{target}': {rel}")
    return len(md_files)


def check_html(errors: list[str]) -> int:
    html_files = sorted(ROOT.glob("*.html"))
    balanced_tags = [
        "html",
        "head",
        "body",
        "main",
        "header",
        "footer",
        "section",
        "nav",
        "script",
        "style",
        "div",
        "table",
    ]
    for f in html_files:
        rel = f.relative_to(ROOT)
        text = f.read_text(encoding="utf-8")
        no_script = re.sub(r"(?is)<script[^>]*>.*?</script>", "<script></script>", text)
        for tag in balanced_tags:
            o = len(re.findall(rf"<{tag}(?:\s|>)", no_script, flags=re.I))
            c = len(re.findall(rf"</{tag}>", no_script, flags=re.I))
            if o != c:
                errors.append(f"[HTML] Dengesiz <{tag}> ({o}/{c}): {rel}")

        # Harici CDN kontrolü (çevrimdışı çalışma garantisi)
        if re.search(r'(?:src|href)\s*=\s*["\']https?://', text, flags=re.I):
            errors.append(f"[HTML-OFFLINE] Harici http/https kaynağı tespit edildi: {rel}")

        for attr_val in re.findall(r'(?:src|href)\s*=\s*["\']([^"\']+)["\']', text, flags=re.I):
            if attr_val.startswith(("#", "http://", "https://", "mailto:", "data:", "javascript:")):
                continue
            resolved = (f.parent / attr_val.split("#", 1)[0]).resolve()
            if not resolved.exists():
                errors.append(f"[HTML-LINK] Kırık yerel bağlantı '{attr_val}': {rel}")
    return len(html_files)


def main() -> int:
    errors: list[str] = []
    files = iter_repo_text_files()
    check_encoding(files, errors)
    svg_count = check_svgs(errors)
    md_count = check_markdown(errors)
    html_count = check_html(errors)

    print(
        f"Kontrol edilen: {len(files)} metin dosyası | {svg_count} SVG | "
        f"{md_count} Markdown | {html_count} HTML"
    )
    if errors:
        print(f"HATA ({len(errors)}):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("BASARILI: Tüm doğrulamalar hatasız geçti.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
