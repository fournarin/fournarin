"""Shared bits for the profile SVGs: colours, fonts, text measuring.

Every SVG embeds only the glyphs it uses (subset WOFF2 as a data URI), so the
files stay small and look the same on every machine.
"""
import base64
import html
import io
import re
from functools import lru_cache
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "scripts" / "fonts"
ICON_DIR = ROOT / "scripts" / "icons"
ASSETS = ROOT / "assets"

THEMES = {
    "light": dict(
        card="#fbf9f6", line="#e6dfd5", grid="#e9e2d8", text="#1f2328",
        muted="#57606a", faint="#8c959f", clay="#cc5228", claysoft="#f6dccf",
        teal="#0d8068", tealsoft="#d5efe8", amber="#a86a0c", ambersoft="#f7e8cc",
        chip="#f1ebe3", track="#ebe4da", shadow="#e9e2d8",
    ),
    "dark": dict(
        card="#121821", line="#283241", grid="#1d2633", text="#e6edf3",
        muted="#9ba6b2", faint="#6e7781", clay="#ff7a4d", claysoft="#3a2119",
        teal="#3ccfae", tealsoft="#123129", amber="#e3b341", ambersoft="#33290f",
        chip="#1a2230", track="#222c3a", shadow="#0b0f15",
    ),
}

# class -> (file, css family, fallback stack)
FONTS = {
    "d": ("bricolage-grotesque-latin-800-normal.woff2", "BG8", "'Segoe UI',Helvetica,Arial,sans-serif", 800),
    "h": ("bricolage-grotesque-latin-600-normal.woff2", "BG6", "'Segoe UI',Helvetica,Arial,sans-serif", 600),
    "s": ("bricolage-grotesque-latin-400-normal.woff2", "BG4", "'Segoe UI',Helvetica,Arial,sans-serif", 400),
    "m": ("jetbrains-mono-latin-400-normal.woff2", "JBM4", "ui-monospace,Menlo,Consolas,monospace", 400),
    "mb": ("jetbrains-mono-latin-700-normal.woff2", "JBM7", "ui-monospace,Menlo,Consolas,monospace", 700),
    "th": ("ibm-plex-sans-thai-thai-400-normal.woff2", "PTH4", "'Leelawadee UI',Tahoma,sans-serif", 400),
}


@lru_cache(None)
def _font(cls):
    return TTFont(FONT_DIR / FONTS[cls][0])


def measure(text, cls, size):
    """Advance width of `text` in px, read from the font's own metrics."""
    f = _font(cls)
    cmap = f.getBestCmap()
    hmtx = f["hmtx"]
    upm = f["head"].unitsPerEm
    total = 0
    for ch in text:
        g = cmap.get(ord(ch))
        total += hmtx[g][0] if g else upm * 0.55
    return total * size / upm


def esc(s):
    return html.escape(s, quote=True)


def _subset_b64(cls, chars):
    f = TTFont(FONT_DIR / FONTS[cls][0])
    opts = Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt"]
    opts.name_IDs = []
    opts.notdef_outline = False
    sub = Subsetter(opts)
    sub.populate(text=chars)
    sub.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


TEXT_RE = re.compile(r'<text[^>]*class="([^"]*)"[^>]*>(.*?)</text>', re.S)


def font_css(body):
    """@font-face rules for every font class used in `body`, subset to its glyphs."""
    used = {}
    for classes, inner in TEXT_RE.findall(body):
        inner = html.unescape(re.sub(r"<[^>]+>", "", inner))
        for c in classes.split():
            if c in FONTS:
                used.setdefault(c, set()).update(inner)
    # tspans may switch font class inside a text element
    for classes, inner in re.findall(r'<tspan[^>]*class="([^"]*)"[^>]*>(.*?)</tspan>', body, re.S):
        for c in classes.split():
            if c in FONTS:
                used.setdefault(c, set()).update(html.unescape(inner))
    css = []
    for c, chars in sorted(used.items()):
        file, fam, fallback, weight = FONTS[c]
        chars = "".join(sorted(chars | {" "}))
        css.append(
            f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{_subset_b64(c, chars)}) format('woff2')}}"
            f".{c}{{font-family:{fam},{fallback};font-weight:{weight}}}"
        )
    return "".join(css)


def icon_path(name):
    svg = (ICON_DIR / f"{name}.svg").read_text()
    return re.search(r'<path d="([^"]+)"', svg).group(1)


REDUCED = "text{white-space:pre}@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def document(w, h, body, style="", title=""):
    css = font_css(body) + style + REDUCED
    t = f"<title>{esc(title)}</title>" if title else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" fill="none" xml:space="preserve">{t}<style>{css}</style>{body}</svg>'
    )


def card(w, h, t, rx=18):
    return f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{rx}" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'


def text(x, y, s, cls, size, fill, anchor="start", extra=""):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" font-size="{size}" fill="{fill}" xml:space="preserve"{a}{extra}>{esc(s)}</text>'


def chip(x, y, label, t, size=11.5, cls="m", pad=9, h=24, fill=None, color=None, stroke=None):
    w = measure(label, cls, size) + pad * 2
    st = f' stroke="{stroke}"' if stroke else ""
    out = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{fill or t["chip"]}"{st}/>'
        + text(x + pad, y + h / 2 + size * 0.36, label, cls, size, color or t["muted"])
    )
    return out, w


def chips(x, y, labels, t, gap=6, maxw=None, **kw):
    out, cx, cy = [], x, y
    for lab in labels:
        w = measure(lab, kw.get("cls", "m"), kw.get("size", 11.5)) + 2 * kw.get("pad", 9)
        if maxw and cx + w > x + maxw:
            cx, cy = x, cy + kw.get("h", 24) + gap
        s, w = chip(cx, cy, lab, t, **kw)
        out.append(s)
        cx += w + gap
    return "".join(out)


def save(name, svg):
    ASSETS.mkdir(exist_ok=True)
    p = ASSETS / name
    p.write_text(svg)
    return p
