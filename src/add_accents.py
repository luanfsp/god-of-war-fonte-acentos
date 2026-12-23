#!/usr/bin/env python3
"""Adds Portuguese accent glyphs to a locally supplied God of War TrueType font."""
import argparse
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.cu2quPen import Cu2QuPen

PAIRS = {
    "aacute": ("a", "acute"), "agrave": ("a", "grave"),
    "acircumflex": ("a", "circumflex"), "atilde": ("a", "tilde"),
    "eacute": ("e", "acute"), "ecircumflex": ("e", "circumflex"),
    "iacute": ("i", "acute"), "oacute": ("o", "acute"),
    "ocircumflex": ("o", "circumflex"), "otilde": ("o", "tilde"),
    "uacute": ("u", "acute"), "ccedilla": ("c", "cedilla"),
    "Aacute": ("A", "acute"), "Agrave": ("A", "grave"),
    "Acircumflex": ("A", "circumflex"), "Atilde": ("A", "tilde"),
    "Eacute": ("E", "acute"), "Ecircumflex": ("E", "circumflex"),
    "Iacute": ("I", "acute"), "Oacute": ("O", "acute"),
    "Ocircumflex": ("O", "circumflex"), "Otilde": ("O", "tilde"),
    "Uacute": ("U", "acute"), "Ccedilla": ("C", "cedilla"),
}
UNICODE = {
    "aacute": 0x00E1, "agrave": 0x00E0, "acircumflex": 0x00E2,
    "atilde": 0x00E3, "eacute": 0x00E9, "ecircumflex": 0x00EA,
    "iacute": 0x00ED, "oacute": 0x00F3, "ocircumflex": 0x00F4,
    "otilde": 0x00F5, "uacute": 0x00FA, "ccedilla": 0x00E7,
    "Aacute": 0x00C1, "Agrave": 0x00C0, "Acircumflex": 0x00C2,
    "Atilde": 0x00C3, "Eacute": 0x00C9, "Ecircumflex": 0x00CA,
    "Iacute": 0x00CD, "Oacute": 0x00D3, "Ocircumflex": 0x00D4,
    "Otilde": 0x00D5, "Uacute": 0x00DA, "Ccedilla": 0x00C7,
}


def polygon(pen, points):
    pen.moveTo(points[0])
    for point in points[1:]:
        pen.lineTo(point)
    pen.closePath()


def top_ink_center(glyph, glyf, bounds):
    """Find the horizontal center of the glyph's actual top contour."""
    recording = RecordingPen()
    glyph.draw(recording, glyf)
    top_y = bounds[3]
    height = max(1, bounds[3] - bounds[1])
    tolerance = max(12, height * 0.025)
    xs = []

    def collect(value):
        if isinstance(value, tuple) and len(value) == 2 and all(
            isinstance(v, (int, float)) for v in value
        ):
            px, py = value
            if py >= top_y - tolerance:
                xs.append(px)
        elif isinstance(value, (tuple, list)):
            for item in value:
                collect(item)

    for _, points in recording.value:
        collect(points)

    if xs:
        return (min(xs) + max(xs)) / 2
    return (bounds[0] + bounds[2]) / 2


def add_mark(pen, kind, x, y, w, h):
    if kind in ("tilde", "cedilla"):
        pen = Cu2QuPen(pen, max_err=1.0)

    if kind == "acute":
        t = max(48, h * 0.38)
        polygon(pen, [(x, y), (x + t, y), (x + w, y + h), (x + w - t, y + h)])
    elif kind == "grave":
        t = max(48, h * 0.38)
        polygon(pen, [(x, y + h), (x + t, y + h), (x + w, y), (x + w - t, y)])
    elif kind == "circumflex":
        t = max(28, h * 0.19)
        polygon(pen, [(x, y), (x + t, y), (x + w / 2, y + h * 0.62),
                      (x + w - t, y), (x + w, y), (x + w / 2, y + h)])
    elif kind == "tilde":
        pen.moveTo((x, y + h * 0.78))
        pen.curveTo((x + w * 0.17, y + h * 0.78),
                    (x + w * 0.30, y + h * 0.18),
                    (x + w * 0.50, y + h * 0.18))
        pen.curveTo((x + w * 0.70, y + h * 0.18),
                    (x + w * 0.83, y + h * 0.78),
                    (x + w, y + h * 0.78))
        pen.lineTo((x + w * 0.91, y + h))
        pen.curveTo((x + w * 0.72, y + h),
                    (x + w * 0.63, y + h * 0.43),
                    (x + w * 0.50, y + h * 0.43))
        pen.curveTo((x + w * 0.37, y + h * 0.43),
                    (x + w * 0.28, y + h),
                    (x + w * 0.09, y + h))
        pen.closePath()
    elif kind == "cedilla":
        pen.moveTo((x + w * 0.10, y + h))
        pen.curveTo((x + w * 0.43, y + h * 0.98),
                    (x + w * 0.60, y + h * 0.77),
                    (x + w * 0.55, y + h * 0.52))
        pen.curveTo((x + w * 0.52, y + h * 0.30),
                    (x + w * 0.37, y + h * 0.13),
                    (x + w * 0.20, y + h * 0.06))
        pen.lineTo((x + w * 0.43, y - h * 0.12))
        pen.curveTo((x + w * 0.76, y + h * 0.04),
                    (x + w * 0.91, y + h * 0.31),
                    (x + w * 0.84, y + h * 0.62))
        pen.curveTo((x + w * 0.77, y + h * 0.96),
                    (x + w * 0.43, y + h * 1.12),
                    (x + w * 0.10, y + h))
        pen.closePath()


def main():
    parser = argparse.ArgumentParser(description="Adiciona acentos PT-BR à fonte God of War.")
    parser.add_argument("input_font", help="Fonte original GODOFWAR.TTF")
    parser.add_argument("output_font", help="Arquivo TTF de saída")
    args = parser.parse_args()

    font = TTFont(args.input_font)
    if "glyf" not in font or "hmtx" not in font:
        raise SystemExit("Esta versao do script requer uma fonte TrueType com tabela glyf.")

    glyph_order = font.getGlyphOrder()
    cmap_tables = [table for table in font["cmap"].tables if table.isUnicode()]
    cmap = {}
    for table in cmap_tables:
        cmap.update(table.cmap)
    hmtx = font["hmtx"].metrics
    glyf = font["glyf"]
    upm = font["head"].unitsPerEm

    for name, (base, mark) in PAIRS.items():
        base_name = cmap.get(ord(base), base)
        if base_name not in glyf:
            raise SystemExit(f"Glifo base nao encontrado: {base}")
        base_glyph = glyf[base_name]
        pen = TTGlyphPen(glyf)
        base_glyph.draw(pen, glyf)
        bounds_pen = BoundsPen(glyf)
        base_glyph.draw(bounds_pen, glyf)
        if not bounds_pen.bounds:
            raise SystemExit(f"Nao foi possivel medir o glifo: {base}")
        x_min, y_min, x_max, y_max = bounds_pen.bounds
        width = max(100, x_max - x_min)
        ink_center = top_ink_center(base_glyph, glyf, bounds_pen.bounds)

        if mark == "cedilla":
            mark_w = upm * 0.25
            mark_h = upm * 0.17
            mark_x = (x_min + x_max - mark_w) / 2 + upm * 0.015
            mark_y = y_min - mark_h * 0.92
        elif mark in ("acute", "grave"):
            mark_w = max(upm * 0.18, width * 0.44)
            mark_h = upm * 0.14
            mark_x = ink_center - mark_w / 2
            mark_y = y_max + upm * 0.035
        elif mark == "tilde":
            mark_w = max(upm * 0.19, width * 0.52)
            mark_h = upm * 0.105
            mark_x = ink_center - mark_w / 2
            mark_y = y_max + upm * 0.035
        elif mark == "circumflex":
            mark_w = max(upm * 0.17, width * 0.42)
            mark_h = upm * 0.12
            mark_x = ink_center - mark_w / 2
            mark_y = y_max + upm * 0.035
        else:
            mark_w = max(upm * 0.16, width * 0.42)
            mark_h = upm * 0.12
            mark_x = ink_center - mark_w / 2
            mark_y = y_max + upm * 0.035

        add_mark(pen, mark, mark_x, mark_y, mark_w, mark_h)
        glyf[name] = pen.glyph()
        if name not in glyph_order:
            glyph_order.append(name)
        advance, lsb = hmtx[base_name]
        hmtx[name] = (advance, lsb)
        for table in cmap_tables:
            table.cmap[UNICODE[name]] = name

    font.setGlyphOrder(glyph_order)
    font["maxp"].numGlyphs = len(glyph_order)
    if "name" in font:
        for record in font["name"].names:
            if record.nameID in (1, 4, 6):
                try:
                    old = record.toUnicode()
                    if record.nameID in (1, 4):
                        new = old + " PT-BR"
                    else:
                        new = old.replace(" ", "") + "-PTBR"
                    record.string = new.encode(record.getEncoding())
                except Exception:
                    pass

    output_path = Path(args.output_font)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    font.save(output_path)
    print(f"Fonte PT-BR gerada: {output_path}")
    print(f"Glifos adicionados: {len(PAIRS)}")


if __name__ == "__main__":
    main()
