#!/usr/bin/env python3
"""Extract an inline SVG and render a diagram-only PNG from self-contained HTML."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


SVG_PATTERN = re.compile(r"<svg\b[^>]*>.*?</svg>", re.IGNORECASE | re.DOTALL)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export the single inline SVG in a UiPath diagram HTML file."
    )
    parser.add_argument("html", type=Path, help="Self-contained diagram HTML file")
    parser.add_argument("--svg", action="store_true", help="Write an SVG export")
    parser.add_argument("--png", action="store_true", help="Write a PNG export")
    parser.add_argument("--output-dir", type=Path, help="Output directory; defaults beside HTML")
    parser.add_argument("--browser", help="Chrome, Edge, or Chromium executable")
    parser.add_argument("--width", type=int, default=1600, help="PNG width; default 1600")
    parser.add_argument("--height", type=int, default=900, help="PNG height; default 900")
    parser.add_argument("--force", action="store_true", help="Replace existing SVG or PNG")
    return parser.parse_args()


def extract_svg(html_path: Path) -> str:
    html = html_path.read_text(encoding="utf-8")
    matches = SVG_PATTERN.findall(html)
    if len(matches) != 1:
        raise ValueError(f"expected exactly one inline SVG, found {len(matches)}")
    svg = matches[0].strip()
    ET.fromstring(svg)
    return svg


def browser_candidates() -> list[str]:
    candidates = [
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
        "microsoft-edge",
        "msedge",
    ]
    if sys.platform == "win32":
        roots = [
            os.environ.get("PROGRAMFILES"),
            os.environ.get("PROGRAMFILES(X86)"),
            os.environ.get("LOCALAPPDATA"),
        ]
        suffixes = [
            Path("Google/Chrome/Application/chrome.exe"),
            Path("Microsoft/Edge/Application/msedge.exe"),
            Path("Chromium/Application/chrome.exe"),
        ]
        candidates.extend(str(Path(root) / suffix) for root in roots if root for suffix in suffixes)
    elif sys.platform == "darwin":
        candidates.extend(
            [
                "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                "/Applications/Chromium.app/Contents/MacOS/Chromium",
            ]
        )
    return candidates


def resolve_browser(requested: str | None) -> str | None:
    candidates = [requested] if requested else browser_candidates()
    for candidate in candidates:
        if not candidate:
            continue
        expanded = Path(candidate).expanduser()
        if expanded.is_file():
            return str(expanded.resolve())
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    return None


def ensure_writable(targets: list[Path], force: bool) -> None:
    existing = [str(path) for path in targets if path.exists()]
    if existing and not force:
        joined = ", ".join(existing)
        raise FileExistsError(f"output already exists: {joined}; use a versioned name or --force")


def png_dimensions(path: Path) -> tuple[int, int]:
    header = path.read_bytes()[:24]
    if len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("browser output is not a valid PNG")
    return struct.unpack(">II", header[16:24])


def render_png(browser: str, html_path: Path, png_path: Path, width: int, height: int) -> None:
    with tempfile.TemporaryDirectory(prefix="uipath-diagram-") as profile:
        command = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--window-size={width},{height}",
            f"--user-data-dir={profile}",
            f"--screenshot={png_path}",
            html_path.as_uri(),
        ]
        result = subprocess.run(command, capture_output=True, text=True, timeout=60, check=False)
    if result.returncode != 0 or not png_path.exists():
        details = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"browser PNG render failed ({result.returncode}): {details}")
    actual = png_dimensions(png_path)
    if actual != (width, height):
        raise RuntimeError(f"expected PNG {width}x{height}, found {actual[0]}x{actual[1]}")


def main() -> int:
    args = parse_args()
    html_path = args.html.expanduser().resolve()
    if not html_path.is_file():
        print(f"ERROR: HTML file not found: {html_path}", file=sys.stderr)
        return 2
    if args.width <= 0 or args.height <= 0:
        print("ERROR: width and height must be positive", file=sys.stderr)
        return 2

    export_svg = args.svg or not (args.svg or args.png)
    export_png = args.png or not (args.svg or args.png)
    output_dir = (args.output_dir or html_path.parent).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    svg_path = output_dir / f"{html_path.stem}.svg"
    png_path = output_dir / f"{html_path.stem}.png"
    targets = ([svg_path] if export_svg else []) + ([png_path] if export_png else [])

    try:
        ensure_writable(targets, args.force)
        svg = extract_svg(html_path)
        if export_svg:
            svg_path.write_text(svg + "\n", encoding="utf-8")
            print(f"SVG: {svg_path}")

        if export_png:
            browser = resolve_browser(args.browser)
            if not browser:
                raise RuntimeError(
                    "PNG export requires an installed Chrome, Edge, or Chromium browser; "
                    "provide its path with --browser"
                )
            render_png(browser, html_path, png_path, args.width, args.height)
            print(f"PNG: {png_path}")
    except (FileExistsError, OSError, RuntimeError, ValueError, ET.ParseError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
