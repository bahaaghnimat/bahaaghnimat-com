#!/usr/bin/env python3
"""Generates logo SVG paths from Instrument Serif outlines. Run with /tmp/v/bin/python."""
import json, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = {"rg": "/tmp/fonts/rg.ttf", "it": "/tmp/fonts/it.ttf"}
tt = {k: TTFont(v) for k, v in FONTS.items()}
hbf = {}
for k, v in FONTS.items():
    blob = hb.Blob.from_file_path(v); face = hb.Face(blob); hbf[k] = hb.Font(face)

def shape(key, text, size, x0=0.0, base=0.0):
    """returns list of (d, advance_x_end) per glyph and the end x"""
    f = hbf[key]; buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": False})
    gs = tt[key].getGlyphSet(); order = tt[key].getGlyphOrder()
    upem = tt[key]["head"].unitsPerEm; sc = size / upem
    x = x0; out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
        tp = TransformPen(pen, (sc, 0, 0, -sc, x + pos.x_offset * sc, base - pos.y_offset * sc))
        gs[name].draw(tp)
        d = pen.getCommands()
        if d: out.append(d)
        x += pos.x_advance * sc
    return out, x

SIZE = 120
# wordmark: "Bahaa" (regular) + "Ghnimat" (italic)
a, x1 = shape("rg", "Bahaa", SIZE, 0, 100)
b, x2 = shape("it", "Ghnimat", SIZE, x1 + SIZE * 0.16, 100)
word = {"w": round(x2, 1), "h": 140, "reg": a, "ital": b}

# monogram: B regular + G italic overlapping
mb, xb = shape("rg", "B", 150, 0, 120)
mg, xg = shape("it", "G", 150, xb - 150 * 0.16, 120)
mono = {"reg": mb, "ital": mg, "w": round(xg, 1)}
json.dump({"word": word, "mono": mono}, open("/home/antigravity/bahaaghnimat-site/tools/logo_paths.json", "w"))
print(word["w"], mono["w"], len(a), len(b))

# preview svgs
def svg(w, h, body, bg="#06080c"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-20} {-10} {w+40} {h+20}" width="{(w+40)*3}" height="{(h+20)*3}"><rect x="-20" y="-10" width="{w+40}" height="{h+20}" fill="{bg}"/>{body}</svg>'
body = "".join(f'<path d="{d}" fill="#f4f0e8"/>' for d in a) + "".join(f'<path d="{d}" fill="#e6c27d"/>' for d in b)
open("/tmp/word.svg", "w").write(svg(word["w"], 140, body))
body = "".join(f'<path d="{d}" fill="#f4f0e8"/>' for d in mb) + "".join(f'<path d="{d}" fill="#e6c27d"/>' for d in mg)
open("/tmp/mono.svg", "w").write(svg(mono["w"], 160, body))
import cairosvg
cairosvg.svg2png(url="/tmp/word.svg", write_to="/tmp/word.png"); cairosvg.svg2png(url="/tmp/mono.svg", write_to="/tmp/mono.png")
