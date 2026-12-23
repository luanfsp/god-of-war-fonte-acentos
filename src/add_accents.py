#!/usr/bin/env python3
"""Adds Portuguese accent glyphs to a locally supplied God of War font."""
import argparse
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen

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

def add_mark(pen, kind, x, y, w, h):
    t = max(22, h * 0.075)
    if kind == "acute":
        polygon(pen, [(x, y), (x+t, y), (x+w, y+h), (x+w-t, y+h)])
    elif kind == "grave":
        polygon(pen, [(x, y+h), (x+t, y+h), (x+w, y), (x+w-t, y)])
    elif kind == "circumflex":
        polygon(pen, [(x, y), (x+t, y), (x+w/2, y+h*0.62),
                      (x+w-t, y), (x+w, y), (x+w/2, y+h)])
    elif kind == "tilde":
        polygon(pen, [(x, y+h*0.25), (x+t, y+h*0.25),
                      (x+w*0.55, y+h*0.78), (x+w-t, y+h*0.78),
                      (x+w, y+h*0.78), (x+w*0.45, y+h*0.22),
                      (x+t, y+h*0.22)])
    elif kind == "cedilla":
        polygon(pen, [(x+w*0.25, y+h), (x+w*0.75, y+h),
                      (x+w*0.65, y), (x+w*0.25, y-h*0.18),
                      (x+w*0.05, y-h*0.18)])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_font")
    parser.add_argument("output_font")
    args = parser.parse_args()
    font = TTFont(args.input_font)
    glyph_order = font.getGlyphOrder()
    cmap_tables = [t for t in font["cmap"].tables if t.isUnicode()]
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
        bounds = BoundsPen(glyf)
        base_glyph.draw(bounds, glyf)
        if not bounds.bounds:
            raise SystemExit(f"Nao foi possivel medir o glifo: {base}")
        x_min, y_min, x_max, y_max = bounds.bounds
        width = max(100, x_max - x_min)
        mark_w = max(upm * 0.13, width * 0.42)
        mark_h = upm * 0.12
        if mark == "cedilla":
            mark_x = x_min + width * 0.32
            mark_y = y_min - upm * 0.04
        else:
            mark_x = x_min + width * 0.30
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
    font.save(args.output_font)
    print(f"Fonte PT-BR gerada: {args.output_font}")
    print(f"Glifos adicionados: {len(PAIRS)}")

if __name__ == "__main__":
    main()
