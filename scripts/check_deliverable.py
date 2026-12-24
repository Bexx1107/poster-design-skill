#!/usr/bin/env python3
"""Deterministic anti-slop, font-audit, HTML, PDF, and MP4 verifier for poster-design-skill."""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys


BANNED_COPY_PATTERNS = [
    (r"—", "em_dash", "Remove em-dash (—); rewrite with natural punctuation or split sentences."),
    (r"\b(ISO|SHUTTER|NEG\.|REC|RAW)\b", "fake_camera_hud", "Remove cliché camera/HUD metadata labels."),
    (r"●", "corner_dot", "Remove cliché corner dots (●)."),
]

# Optional T-V register-consistency check for languages with informal vs formal address (enable via --check-register)
INF_PRONOUNS = re.compile(r"\b(ti|tvoj|tvoja|tvoje|imaš|delaš|tu|ton|ta|tes|du|dein|deine|tú|tuyo|tuya)\b", re.I)
FRM_PRONOUNS = re.compile(r"\b(vi|vaš|vaša|vaše|imate|delate|vous|votre|vos|Sie|Ihr|Ihre|usted|suyo|suya)\b", re.I)


def check_copy_text(text: str, label: str = "copy", check_register: bool = False) -> list[dict]:
    issues = []
    for pat, code, msg in BANNED_COPY_PATTERNS:
        hits = re.findall(pat, text)
        if hits:
            issues.append({"severity": "error", "code": code, "target": label, "message": f"{msg} (found {len(hits)}x)"})
    for idx, line in enumerate(text.splitlines(), 1):
        if line.count("·") >= 2:
            issues.append({"severity": "warning", "code": "middot_list", "target": f"{label}:L{idx}", "message": f"Multiple middle dots (·) on one line feel web-template-like: {line.strip()[:80]}"})
    if check_register and INF_PRONOUNS.search(text) and FRM_PRONOUNS.search(text):
        inf = sorted(set(m.group(0).lower() for m in INF_PRONOUNS.finditer(text)))
        frm = sorted(set(m.group(0).lower() for m in FRM_PRONOUNS.finditer(text)))
        issues.append({"severity": "error", "code": "pronoun_shift", "target": label, "message": f"Mixed informal ({inf}) and formal ({frm}) address; keep one register consistent."})
    return issues


def check_page_json(path: pathlib.Path, check_register: bool = False) -> tuple[list[dict], dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    issues = []
    fonts_used: dict[str, list[str]] = {}
    for layer in data.get("layers", []):
        if layer.get("type") == "text":
            txt = layer.get("text") or ""
            font = layer.get("font") or "(unset)"
            fonts_used.setdefault(font, []).append(txt.replace("\n", " ")[:24])
            issues.extend(check_copy_text(txt, f"{path.name}:{layer.get('id', '?')}", check_register=check_register))
    summary = {"page_id": data.get("id"), "label": data.get("label"), "layer_count": len(data.get("layers", [])), "fonts_used": fonts_used}
    return issues, summary


def check_html(path: pathlib.Path) -> list[dict]:
    html = path.read_text(encoding="utf-8")
    issues = []
    uses_html_to_image = "html-to-image" in html.lower() or "htmltoimage" in html.lower()
    if uses_html_to_image:
        for m in re.finditer(r"<link[^>]+fonts\.googleapis\.com[^>]*>", html, re.I):
            tag = m.group(0)
            if "stylesheet" not in tag.lower():
                continue
            if "crossorigin" not in tag.lower():
                issues.append({"severity": "error", "code": "missing_font_crossorigin", "target": path.name, "message": "Google Fonts <link> missing crossorigin='anonymous' (breaks html-to-image PNG font export)."})
    if "repeat: -1" in html or "repeat:-1" in html:
        issues.append({"severity": "error", "code": "infinite_repeat", "target": path.name, "message": "Use a finite repeat count for deterministic video renders (no repeat: -1)."})
    if "Math.random(" in html:
        issues.append({"severity": "error", "code": "nondeterministic_random", "target": path.name, "message": "Avoid Math.random() inside deterministic render timelines."})
    if re.search(r'to\([^)]*scale\s*:\s*1\.01\d', html):
        issues.append({"severity": "warning", "code": "micro_scale_jitter", "target": path.name, "message": "Tiny micro-scale drift (~1.01x) can cause integer pixel stair-stepping; use >=1.04x with force3D: true at 60fps."})
    return issues


def check_pdf(path: pathlib.Path) -> tuple[list[dict], dict]:
    issues = []
    if not path.is_file():
        return [{"severity": "error", "code": "missing_pdf", "target": str(path), "message": "PDF file does not exist."}], {}
    data = path.read_bytes()
    counts = [int(x) for x in re.findall(rb"/Count\s+(\d+)", data)]
    if not data.startswith(b"%PDF-1."):
        issues.append({"severity": "error", "code": "bad_pdf_header", "target": path.name, "message": "Missing valid %PDF-1.x header."})
    if not data.rstrip().endswith(b"%%EOF"):
        issues.append({"severity": "error", "code": "missing_pdf_eof", "target": path.name, "message": "Missing %%EOF trailer (file may be truncated)."})
    if not counts:
        issues.append({"severity": "error", "code": "missing_pdf_pages", "target": path.name, "message": "No /Count page marker found in PDF."})
    return issues, {"bytes": len(data), "pages": max(counts) if counts else 0}


def find_ffprobe() -> str | None:
    exe = shutil.which("ffprobe")
    if exe:
        return exe
    winget_root = pathlib.Path.home() / "AppData/Local/Microsoft/WinGet/Packages"
    if winget_root.exists():
        matches = list(winget_root.rglob("ffprobe.exe"))
        if matches:
            return str(matches[0])
    return None


def check_mp4(path: pathlib.Path) -> tuple[list[dict], dict]:
    if not path.is_file() or path.stat().st_size == 0:
        return [{"severity": "error", "code": "missing_mp4", "target": str(path), "message": "MP4 missing or empty."}], {}
    ffprobe = find_ffprobe()
    if not ffprobe:
        return [{"severity": "warning", "code": "no_ffprobe", "target": path.name, "message": "ffprobe not found; skipped stream verification."}], {"bytes": path.stat().st_size}
    out = subprocess.check_output(
        [ffprobe, "-v", "error", "-show_entries", "format=duration,size,bit_rate:stream=codec_name,width,height,avg_frame_rate", "-of", "json", str(path)],
        text=True, encoding="utf-8"
    )
    info = json.loads(out)
    return [], {"bytes": path.stat().st_size, "probe": info}


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify deliverables against poster-design-skill rules.")
    ap.add_argument("--text", help="Inline copy text to verify")
    ap.add_argument("--copy", type=pathlib.Path, help="Text/markdown file to verify")
    ap.add_argument("--check-register", action="store_true", help="Flag mixed informal/formal pronouns (T-V distinction) in copy")
    ap.add_argument("--page-json", type=pathlib.Path, help="Layer-editor saved page JSON to audit")
    ap.add_argument("--html", type=pathlib.Path, help="HTML editor or motion composition to check")
    ap.add_argument("--pdf", type=pathlib.Path, help="PDF file to verify")
    ap.add_argument("--mp4", type=pathlib.Path, help="MP4 video file to verify")
    ap.add_argument("--json", action="store_true", help="Output JSON report")
    args = ap.parse_args()

    issues: list[dict] = []
    meta: dict = {}

    if args.text is not None:
        issues.extend(check_copy_text(args.text, "inline_text", check_register=args.check_register))
    if args.copy:
        issues.extend(check_copy_text(args.copy.read_text(encoding="utf-8"), args.copy.name, check_register=args.check_register))
    if args.page_json:
        p_issues, p_meta = check_page_json(args.page_json, check_register=args.check_register)
        issues.extend(p_issues)
        meta["page"] = p_meta
    if args.html:
        issues.extend(check_html(args.html))
    if args.pdf:
        pdf_issues, pdf_meta = check_pdf(args.pdf)
        issues.extend(pdf_issues)
        meta["pdf"] = pdf_meta
    if args.mp4:
        mp4_issues, mp4_meta = check_mp4(args.mp4)
        issues.extend(mp4_issues)
        meta["mp4"] = mp4_meta

    errors = [i for i in issues if i["severity"] == "error"]
    warns = [i for i in issues if i["severity"] == "warning"]

    if args.json:
        print(json.dumps({"ok": len(errors) == 0, "errors": len(errors), "warnings": len(warns), "meta": meta, "issues": issues}, indent=2, ensure_ascii=False))
    else:
        status = "PASS" if not errors else "FAIL"
        print(f"[{status}] {len(errors)} error(s), {len(warns)} warning(s)")
        for i in issues:
            print(f"  - [{i['severity'].upper()}] {i['code']} ({i['target']}): {i['message']}")
        if "page" in meta:
            print(f"  Fonts actually used on '{meta['page']['label']}':")
            for fn, uses in sorted(meta["page"]["fonts_used"].items()):
                print(f"    * {fn}: {uses}")
        if "pdf" in meta:
            print(f"  PDF: {meta['pdf'].get('pages')} pages, {meta['pdf'].get('bytes')} bytes")
        if "mp4" in meta and "probe" in meta["mp4"]:
            st = meta["mp4"]["probe"]["streams"][0]
            fm = meta["mp4"]["probe"]["format"]
            print(f"  MP4: {st['codec_name']} {st['width']}x{st['height']} @ {st['avg_frame_rate']} fps, {fm['duration']}s, {meta['mp4']['bytes']} bytes")

    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
