#!/usr/bin/env python3
"""
Render & validate Warm-Stone Editorial SVG diagrams into crisp Retina PNGs
and/or lossless vector PDFs (`diagram` skill).

Features:
1. `--check-env` inspects `rsvg-convert`, `cairosvg`, and Latin/CJK font availability.
2. Validates SVG structure (valid XML, explicit `viewBox`, warm-stone outer mat,
   no broken font stacks) before rendering.
3. Exports high-DPI Retina PNG (`--format png`, default 2x zoom / ~192-220 DPI)
   and/or lossless vector PDF (`--format pdf` or `--format both`) via `rsvg-convert`
   with automatic `cairosvg` fallback.
"""

from __future__ import annotations

import argparse
import os
import platform
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


WARM_MAT_HEX = {"#e8e6dc", "#e8e5dc", "#eae7df", "#ebe8df"}
BANNED_LEGACY_HEX = {"#b83333", "#6d4dc7"}


def _find_tool(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    for d in ("/opt/homebrew/bin", "/usr/local/bin", "/usr/bin"):
        candidate = Path(d) / name
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    return None


def _install_hint() -> str:
    system = platform.system()
    if system == "Darwin":
        return "brew install librsvg  # or: python3 -m pip install cairosvg"
    if system == "Windows":
        return "python3 -m pip install cairosvg"
    return "sudo apt install librsvg2-bin  # or: python3 -m pip install cairosvg"


def check_environment() -> int:
    print(f"[Environment Check] OS={platform.system()} ({platform.machine()})")
    rsvg = _find_tool("rsvg-convert")
    has_cairosvg = False
    try:
        import cairosvg  # type: ignore # noqa: F401

        has_cairosvg = True
    except Exception:
        pass

    ok = bool(rsvg or has_cairosvg)
    impl = "rsvg-convert" if rsvg else ("cairosvg" if has_cairosvg else "none")
    print(f"  svg renderer : {'OK' if ok else 'MISSING (REQUIRED)'} ({impl})")
    if not ok:
        print(f"    install -> {_install_hint()}")

    fc_list = _find_tool("fc-list")
    if fc_list:
        res = subprocess.run([fc_list, ":", "family"], capture_output=True, text=True)
        if res.returncode == 0:
            installed = {
                name.strip().lower()
                for line in res.stdout.splitlines()
                for name in line.split(",")
                if name.strip()
            }
            slots = [
                ("Latin Sans", ["Helvetica Neue", "Inter", "Noto Sans", "Liberation Sans", "Arial"]),
                ("CJK Sans  ", ["PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", "Source Han Sans SC", "STHeiti", "Microsoft YaHei"]),
                ("Monospace ", ["Maple Mono NF CN", "JetBrains Mono", "Fira Code", "DejaVu Sans Mono", "Menlo"]),
            ]
            print("[Font Resolution Preview]")
            for label, candidates in slots:
                match = next((f for f in candidates if f.lower() in installed), None)
                print(f"  {label}: {match or '(system fallback)'}")

    return 0 if ok else 1


def lint_svg(svg_path: Path) -> tuple[list[str], list[str]]:
    """Run structural & Anthropic Warm-Stone quality-gate checks on an SVG file.

    Returns (errors, warnings).
    """
    errors: list[str] = []
    warnings: list[str] = []
    try:
        tree = ET.parse(svg_path)
    except ET.ParseError as exc:
        print(f"[ERROR] Invalid XML in {svg_path.name}: {exc}", file=sys.stderr)
        sys.exit(1)

    root = tree.getroot()
    if not root.attrib.get("viewBox"):
        errors.append("Missing explicit viewBox attribute (needed for predictable PNG/PDF scaling).")

    # Check outer warm-stone mat & rounded corners
    rects = [el for el in root.iter() if el.tag.endswith("rect")]
    fills = {r.attrib.get("fill", "").strip().lower() for r in rects[:4]}
    if not (fills & WARM_MAT_HEX):
        warnings.append("Outer warm-stone mat (#E8E6DC / #E8E5DC) not detected in top-level rects.")
    elif rects and rects[0].attrib.get("fill", "").strip().lower() in WARM_MAT_HEX and not rects[0].attrib.get("rx"):
        warnings.append("Outer warm-stone mat lacks rounded corners (rx=\"14\").")

    # Ban drop-shadow filters
    if any(el.tag.endswith("feDropShadow") for el in root.iter()):
        errors.append("feDropShadow detected; Warm-Stone editorial style uses flat gallery mats with zero shadows.")

    # Check legacy harsh colors
    for el in root.iter():
        for attr in ("fill", "stroke"):
            val = el.attrib.get(attr, "").strip().lower()
            if val in BANNED_LEGACY_HEX:
                warnings.append(f"Legacy harsh accent `{val}` detected; use <= 2 organic Anthropic accents.")
                break

    # Detect stage Y to spot stacked top headers
    stage_y = 16.0
    for r in rects[1:4]:
        if r.attrib.get("fill", "").strip().lower() in {"#fafaf8", "#faf9f5", "#ffffff"}:
            try:
                stage_y = float(r.attrib.get("y", "16"))
            except ValueError:
                pass
            break

    texts = [el for el in root.iter() if el.tag.endswith("text")]
    top_header_lines: list[str] = []
    tiny_count = 0
    total_cjk_equiv = 0
    for t in texts:
        txt = "".join(t.itertext()).strip()
        if not txt:
            continue
        cjk = len(re.findall(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]", txt))
        asc = len(re.findall(r"[A-Za-z0-9_./:-]", txt))
        total_cjk_equiv += cjk + (asc + 1) // 2

        if re.search(r"(?i)\bFIG(?:URE)?\s*0?\d+\b", txt):
            errors.append(f"Redundant `FIG XX` eyebrow inside SVG (`{txt[:50]}`); omit figure numbering inside SVG.")
        try:
            ty = float(t.attrib.get("y", "999"))
        except ValueError:
            ty = 999.0
        if stage_y > 24 and ty < stage_y:
            top_header_lines.append(txt)

        fs_raw = t.attrib.get("font-size", "")
        if fs_raw:
            try:
                if float(re.sub(r"px$", "", fs_raw.strip())) < 9.0:
                    tiny_count += 1
            except ValueError:
                pass

    if len(top_header_lines) >= 2:
        errors.append(
            f"Detected {len(top_header_lines)} stacked header lines in top mat; use headerless mat in PDFs or <= 1 short headline."
        )
    if tiny_count:
        warnings.append(f"Detected {tiny_count} text elements below 9.0px; keep readable labels >= 10.2px.")
    if total_cjk_equiv > 460:
        warnings.append(
            f"SVG contains ~{total_cjk_equiv} CJK-equiv chars; verify via Squint/Blur Test that it is visual encoding, not text-in-boxes."
        )

    return errors, warnings


def render_one(
    svg_path: Path,
    out_dir: Path | None,
    out_file: Path | None,
    fmt: str,
    scale: float,
    rsvg: str | None,
    strict: bool = False,
) -> list[Path]:
    errors, warnings = lint_svg(svg_path)
    for e in errors:
        print(f"  [ERROR] {svg_path.name}: {e}", file=sys.stderr)
    for w in warnings:
        print(f"  [WARN] {svg_path.name}: {w}", file=sys.stderr)
    if strict and errors:
        print(f"[BLOCKED] {svg_path.name} failed --strict SVG quality gate.", file=sys.stderr)
        sys.exit(2)

    formats = ["png", "pdf"] if fmt == "both" else [fmt]
    outputs: list[Path] = []

    for target_fmt in formats:
        if out_file and len(formats) == 1:
            dest = out_file
        else:
            target_dir = out_dir if out_dir else svg_path.parent
            target_dir.mkdir(parents=True, exist_ok=True)
            dest = target_dir / svg_path.with_suffix(f".{target_fmt}").name

        dest.parent.mkdir(parents=True, exist_ok=True)

        if rsvg:
            cmd = [rsvg, "-f", target_fmt]
            if target_fmt == "png":
                cmd.extend(["-z", f"{scale:g}"])
            cmd.extend(["-o", str(dest), str(svg_path)])
            proc = subprocess.run(cmd)
            if proc.returncode != 0:
                sys.exit(proc.returncode)
        else:
            try:
                import cairosvg  # type: ignore

                if target_fmt == "png":
                    cairosvg.svg2png(url=str(svg_path), write_to=str(dest), scale=scale)
                else:
                    cairosvg.svg2pdf(url=str(svg_path), write_to=str(dest))
            except Exception as exc:
                print(
                    f"[ERROR] SVG render failed ({exc}). Install renderer: {_install_hint()}",
                    file=sys.stderr,
                )
                sys.exit(1)

        size_kb = dest.stat().st_size / 1024.0
        print(f"[OK] {svg_path.name} -> {dest} ({size_kb:.1f} KB)")
        outputs.append(dest)

    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate & render Warm-Stone Editorial SVGs to crisp Retina PNG and/or vector PDF."
    )
    parser.add_argument("input", nargs="?", help="Path to a .svg file or directory containing .svg files")
    parser.add_argument(
        "--check-env",
        action="store_true",
        help="Verify SVG renderer and system font availability, then exit",
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=("png", "pdf", "both"),
        default="png",
        help="Output format (default: png)",
    )
    parser.add_argument(
        "-z",
        "--scale",
        type=float,
        default=2.0,
        help="PNG zoom/Retina scale factor (default: 2.0 -> 1640px wide for 820px SVG)",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Output file path (single SVG + single format) or output directory",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Abort rendering if any SVG quality-gate ERROR is found",
    )
    args = parser.parse_args()

    if args.check_env:
        sys.exit(check_environment())

    if not args.input:
        parser.error("input path is required (or pass --check-env)")

    rsvg = _find_tool("rsvg-convert")
    if not rsvg:
        try:
            import cairosvg  # type: ignore # noqa: F401
        except Exception:
            print(f"[ERROR] No SVG renderer found. Install via: {_install_hint()}", file=sys.stderr)
            sys.exit(1)

    in_path = Path(args.input).expanduser().resolve()
    if not in_path.exists():
        print(f"[ERROR] Path not found: {in_path}", file=sys.stderr)
        sys.exit(1)

    if in_path.is_dir():
        svg_files = sorted(in_path.glob("*.svg"))
        if not svg_files:
            print(f"[ERROR] No .svg files found in {in_path}", file=sys.stderr)
            sys.exit(1)
        out_dir = Path(args.output).expanduser().resolve() if args.output else in_path
        for svg_file in svg_files:
            render_one(svg_file, out_dir, None, args.format, args.scale, rsvg, strict=args.strict)
    else:
        out_file: Path | None = None
        out_dir = None
        if args.output:
            candidate = Path(args.output).expanduser().resolve()
            if candidate.is_dir() or str(args.output).endswith(("/", "\\")) or args.format == "both":
                out_dir = candidate
            else:
                out_file = candidate
        render_one(in_path, out_dir, out_file, args.format, args.scale, rsvg, strict=args.strict)


if __name__ == "__main__":
    main()
