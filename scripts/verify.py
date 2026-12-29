#!/usr/bin/env python3
"""Deterministic verification gate for eda-reg.ru (compliance, SEO, JS, links, sitemap)."""
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent

EXCLUDED_HTML = {
    "tilda_t123_landing_multilang.html",
    "privacy.html",
    "landing_standalone.html",
}

STOP_PATTERNS = [
    (r"\bработа\b", "работа"),
    (r"\bзарплат", "зарплата"),
    (r"\bоплата труда\b", "оплата труда"),
    (r"\bставка\b", "ставка"),
    (r"\bтрудоустройств", "трудоустройство"),
    (r"\bпо ТК\b", "по ТК"),
    (r"\bтрудовые отношения\b", "трудовые отношения"),
    (r"\bсмены\b", "смены"),
    (r"\bрабочие дни\b", "рабочие дни"),
    (r"\bгибкий график\b", "гибкий график"),
    (r"\bсвободный график\b", "свободный график"),
    (r"\bнаши курьеры\b", "наши курьеры"),
    (r"\bсервис доставки еды\b", "сервис доставки еды"),
    (r"39\s?900|34\s?200|31\s?300|28\s?400|25\s?600", "internal_payout_leak"),
]


def main() -> int:
    errors: list[str] = []
    html_files = sorted(
        p for p in ROOT.rglob("*.html")
        if p.name not in EXCLUDED_HTML and "assets/raw" not in p.as_posix()
    )
    if not html_files:
        print("ERROR: No production HTML files found.")
        return 1

    js_checked = 0
    for p in html_files:
        rel = p.relative_to(ROOT).as_posix()
        s = p.read_text(encoding="utf-8")

        if rel != "privacy/index.html" and "115109185" not in s:
            errors.append(f"MISSING_METRIKA: {rel}")

        if "fonts.googleapis.com" in s or "fonts.gstatic.com" in s:
            errors.append(f"EXTERNAL_GOOGLE_FONTS: {rel}")

        if "assets/tokens.css" not in s:
            errors.append(f"MISSING_DESIGN_TOKENS: {rel}")

        if not re.search(r'<link rel="canonical" href="https://eda-reg\.ru/[^"]*"', s):
            errors.append(f"MISSING_CANONICAL: {rel}")

        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                json.loads(m.group(1))
            except Exception as exc:
                errors.append(f"BAD_JSONLD({rel}): {exc}")

        visible = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", s, flags=re.S)
        meta_bits = " ".join(
            x[0] or x[1]
            for x in re.findall(r'<title>(.*?)</title>|<meta[^>]+content="([^"]*)"', s, re.S)
        )
        m_copy = re.search(r"var COPY = \{[\s\S]*?\n    \};", s)
        check_text = visible + " " + meta_bits + " " + (m_copy.group(0) if m_copy else "")
        for pat, lbl in STOP_PATTERNS:
            if re.search(pat, check_text, re.I):
                errors.append(f"STOP_WORD({lbl}): {rel}")

        for val in re.findall(r'(?:href|src)="([^"]+)"', s):
            if not val or val.startswith(("http://", "https://", "mailto:", "tel:", "#", "javascript:", "data:")):
                continue
            clean = val.split("#")[0].split("?")[0]
            if not clean:
                continue
            target = (ROOT / clean.lstrip("/")) if clean.startswith("/") else (p.parent / clean).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                errors.append(f"BROKEN_LINK({rel}): {val}")

        for sc in re.findall(r'<script(?:\s+type="text/javascript")?>(.*?)</script>', s, re.S):
            if not sc.strip():
                continue
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
                tf.write(sc)
                jsp = pathlib.Path(tf.name)
            try:
                res = subprocess.run(["node", "--check", str(jsp)], capture_output=True, text=True)
                if res.returncode != 0:
                    errors.append(f"JS_SYNTAX({rel}): {res.stderr.strip()[:200]}")
                js_checked += 1
            finally:
                jsp.unlink(missing_ok=True)

    # Sitemap XML parity
    sm_path = ROOT / "sitemap.xml"
    try:
        tree = ET.parse(sm_path)
        locs = [el.text for el in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc") if el.text]
        for loc in locs:
            part = loc.replace("https://eda-reg.ru", "").strip("/")
            target = (ROOT / part / "index.html") if part else (ROOT / "index.html")
            if not target.exists():
                errors.append(f"SITEMAP_MISSING_FILE: {loc}")
        if len(locs) != len(html_files):
            errors.append(f"SITEMAP_COUNT_MISMATCH: sitemap={len(locs)} html_files={len(html_files)}")
    except Exception as exc:
        errors.append(f"BAD_SITEMAP_XML: {exc}")

    if errors:
        print(f"VERIFY FAILED ({len(errors)} issues):")
        for e in errors:
            print("  -", e)
        return 1

    print(f"VERIFY PASSED: {len(html_files)} HTML pages, {js_checked} JS blocks, {len(locs)} sitemap URLs, 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
