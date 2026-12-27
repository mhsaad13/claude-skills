#!/usr/bin/env python3
"""Check a .pptx for problems that are easy to miss by eye.

Usage: python3 check_deck.py deck.pptx [--render DIR] [--min-pt 12]
Exit code: 0 when clean, 1 when there are findings, 2 when the file can't be read.
Needs python-pptx. --render also needs LibreOffice (soffice) and pdftoppm.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
except ImportError:
    sys.exit("python-pptx is missing. Install it with: pip install python-pptx")

EMU_PER_PT = 12700
TOLERANCE = 2 * EMU_PER_PT  # ignore rounding: shapes may overhang by 2 pt


def walk(shapes):
    """Yield every shape, including those inside groups, and whether it is grouped."""
    for shape in shapes:
        yield shape, False
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            for inner, _ in walk(shape.shapes):
                yield inner, True


def text_frames(shape):
    if shape.has_text_frame:
        yield shape.text_frame
    if getattr(shape, "has_table", False) and shape.has_table:
        for row in shape.table.rows:
            for cell in row.cells:
                yield cell.text_frame


def alt_text(shape):
    return shape._element.xpath(".//p:cNvPr")[0].get("descr", "").strip()


def check(path, min_pt):
    deck = Presentation(str(path))
    width, height = deck.slide_width, deck.slide_height
    findings = []
    for number, slide in enumerate(deck.slides, 1):
        def add(message, n=number):
            findings.append(f"slide {n}: {message}")

        title = slide.shapes.title
        if title is None or not title.text_frame.text.strip():
            add("no title in the title placeholder (screen readers and outline view need one)")
        words = 0
        for shape, grouped in walk(slide.shapes):
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE and not alt_text(shape):
                add(f"picture '{shape.name}' has no alt text")
            if not grouped and None not in (shape.left, shape.top, shape.width, shape.height):
                over = max(-shape.left, -shape.top,
                           shape.left + shape.width - width, shape.top + shape.height - height)
                if over > TOLERANCE and shape.shape_type != MSO_SHAPE_TYPE.PICTURE:
                    add(f"'{shape.name}' goes {over / EMU_PER_PT:.0f} pt off the slide")
            for frame in text_frames(shape):
                words += len(frame.text.split())
                if shape.is_placeholder and not frame.text.strip():
                    add(f"empty placeholder '{shape.name}'")
                sizes = {r.font.size.pt for p in frame.paragraphs for r in p.runs
                         if r.text.strip() and r.font.size}
                small = [s for s in sizes if s < min_pt]
                if small:
                    add(f"'{shape.name}' has {min(small):g} pt text (minimum {min_pt:g})")
        if words == 0:
            add("no live text: everything is baked into pictures")
    return len(deck.slides), findings


def render(path, out):
    missing = [tool for tool in ("soffice", "pdftoppm") if not shutil.which(tool)]
    if missing:
        print(f"not rendered: {', '.join(missing)} not installed")
        return
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["soffice", "--headless", f"-env:UserInstallation=file://{tmp}/profile",
                        "--convert-to", "pdf", "--outdir", tmp, str(path)],
                       check=True, capture_output=True, timeout=180)
        pdf = Path(tmp) / f"{path.stem}.pdf"
        if not pdf.exists():
            print("not rendered: LibreOffice made no PDF")
            return
        subprocess.run(["pdftoppm", "-png", "-scale-to-x", "1600", "-scale-to-y", "-1",
                        str(pdf), str(out / "slide")], check=True, timeout=180)
    print(f"rendered to {out}/ (open every image and look)")


def main():
    parser = argparse.ArgumentParser(description="Check a .pptx deck.")
    parser.add_argument("deck", type=Path)
    parser.add_argument("--render", type=Path, metavar="DIR")
    parser.add_argument("--min-pt", type=float, default=12)
    args = parser.parse_args()
    try:
        slides, findings = check(args.deck, args.min_pt)
    except Exception as error:  # python-pptx raises many types for a bad file
        print(f"can't read {args.deck}: {error}")
        return 2
    print(f"{slides} slides, {len(findings)} finding(s)")
    for finding in findings:
        print(f"- {finding}")
    if args.render:
        render(args.deck, args.render)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
