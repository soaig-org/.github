"""Draws the images of the organization page (profile/README.md).

    pip install fonttools uharfbuzz
    python assets/profile/generate.py Geist.ttf Unbounded.ttf

The two variable fonts come from https://github.com/google/fonts (ofl/geist, ofl/unbounded).
The text is drawn as paths: GitHub shows the images without any web font.
"""

import pathlib
import re
import sys

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = pathlib.Path(__file__).parent
GEIST, UNBOUNDED = sys.argv[1:3]
LOGO = re.search(r"<svg[^>]*>(.*?)<metadata>", (HERE.parent / "soaig-logo-dark.svg").read_text(), re.S)[1]

INK, ORANGE, PINK, VIOLET = "#0B0D1C", "#FF9F45", "#FF7A9C", "#9C86FF"
THEMES = {
    "light": {"text": "#1B1F3B", "soft": "#565C7D", "line": "#A5ABCB", "box": "#FFFFFF", "gate": "#1B1F3B"},
    "dark": {"text": "#F2F3FB", "soft": "#A9AFCF", "line": "#525B92", "box": "#14172D", "gate": "#0B0D1C"},
}
_fonts = {}


def _font(path, weight):
    if (path, weight) not in _fonts:
        file = pathlib.Path(f"/tmp/soaig-{pathlib.Path(path).stem}-{weight}.ttf")
        instantiateVariableFont(TTFont(path), {"wght": weight}).save(file)
        font = TTFont(file)
        _fonts[path, weight] = (font.getGlyphSet(), font.getGlyphOrder(), font["head"].unitsPerEm,
                                hb.Font(hb.Face(hb.Blob.from_file_path(str(file)))))
    return _fonts[path, weight]


def text(value, x, y, size, fill, weight=500, anchor="middle", path=None, spacing=0.0):
    """The text as one path; returns (svg, width)."""
    glyphs, order, units, shaper = _font(path or GEIST, weight)
    buffer = hb.Buffer()
    buffer.add_str(value)
    buffer.guess_segment_properties()
    hb.shape(shaper, buffer)
    scale, cursor, parts = size / units, 0, []
    for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
        pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.0f}")
        glyphs[order[info.codepoint]].draw(pen)
        if pen.getCommands():
            parts.append(f'<path transform="translate({cursor + position.x_offset:.0f} 0)" d="{pen.getCommands()}"/>')
        cursor += position.x_advance + spacing * units
    width = (cursor - spacing * units) * scale
    left = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
    return (f'<g fill="{fill}" transform="translate({left:.1f} {y}) scale({scale:.5f} -{scale:.5f})">'
            f'{"".join(parts)}</g>', width)


def label(*args, **options):
    return text(*args, **options)[0]


def name(x, y, size, fill="#FFFFFF"):
    """So**ai**g, centred on x."""
    pieces = [("So", 400), ("ai", 700), ("g", 400)]
    options = {"anchor": "start", "path": UNBOUNDED, "spacing": -0.02}
    widths = [text(p, 0, 0, size, fill, weight=w, **options)[1] - 0.02 * size for p, w in pieces]
    left, out = x - sum(widths) / 2, ""
    for (piece, weight), width in zip(pieces, widths):
        out += label(piece, left, y, size, fill, weight=weight, **options)
        left += width
    return out


def logo(x, y, size):
    return f'<g transform="translate({x} {y}) scale({size / 256:.4f})">{LOGO}</g>'


def box(x, y, w, h, title, theme, sub=None, dashed=False):
    dash = ' stroke-dasharray="6 6"' if dashed else ""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{theme["box"]}" stroke="{theme["line"]}" stroke-width="1.8"{dash}/>'
    middle = y + h / 2
    out += label(title, x + w / 2, middle + (-3 if sub else 7), 20, theme["text"], weight=600)
    return out + (label(sub, x + w / 2, middle + 22, 16, theme["soft"]) if sub else "")


def gate(x, y, w, h, theme):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{VIOLET}" opacity=".55" filter="url(#glow)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{theme["gate"]}" stroke="{ORANGE}" stroke-width="2.5"/>')


def line(d, theme, dashed=False, delay=None):
    out = f'<path d="{d}" fill="none" stroke="{theme["line"]}" stroke-width="2"{" stroke-dasharray=\'6 6\'" if dashed else ""}/>'
    if delay is not None:
        out += f'<path class="dot" style="animation-delay:-{delay}s" d="{d}"/>'
    return out


def save(file, width, height, title, body):
    (HERE / file).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">
<style>.dot{{fill:none;stroke:{ORANGE};stroke-width:7;stroke-linecap:round;stroke-dasharray:.1 300;animation:go 3.6s linear infinite}}@keyframes go{{to{{stroke-dashoffset:-300.1}}}}@media(prefers-reduced-motion:reduce){{.dot{{display:none}}}}</style>
<defs><filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="14"/></filter></defs>
{body}
</svg>
''')


def banner():
    lights = "".join(
        f'<radialGradient id="{key}" cx="{cx}" cy="{cy}" r="{r}"><stop stop-color="{color}" stop-opacity="{opacity}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
        for key, cx, cy, r, color, opacity in (("v", ".5", "0", ".62", "#6B4DFF", ".5"), ("p", ".96", "1", ".5", PINK, ".22"), ("o", ".02", "1", ".45", ORANGE, ".16")))
    body = f'''<defs>{lights}
<linearGradient id="t" gradientUnits="userSpaceOnUse" x1="250" y1="0" x2="630" y2="0"><stop stop-color="{ORANGE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<pattern id="d" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="13" cy="13" r="1" fill="#FFFFFF" opacity=".13"/></pattern></defs>
<rect width="880" height="430" rx="24" fill="{INK}"/><rect width="880" height="430" rx="24" fill="url(#d)"/>
{"".join(f'<rect width="880" height="430" rx="24" fill="url(#{key})"/>' for key in "vpo")}
<rect x=".75" y=".75" width="878.5" height="428.5" rx="23.5" fill="none" stroke="#FFFFFF" stroke-opacity=".12" stroke-width="1.5"/>'''
    body += logo(374, 14, 132) + name(440, 180, 40)
    body += label("All your APIs.", 440, 266, 66, "#FFFFFF", weight=600, spacing=-0.035)
    # The gradient is in the space of the page: the text is a mask, not a fill
    door = label("One door.", 440, 334, 66, "#FFFFFF", weight=600, spacing=-0.035)
    body += f'<mask id="m">{door}</mask><rect x="200" y="270" width="480" height="90" fill="url(#t)" mask="url(#m)"/>'
    body += label("API Gateway + APP Gateway + AI Gateway + WAF", 440, 388, 23, "#C9CDE6", weight=400)
    save("banner.svg", 880, 430, "Soaig. All your APIs. One door.", body)


def button(file, title, width, primary=False):
    fill, stroke, color = (ORANGE, ORANGE, INK) if primary else (INK, "#525B92", "#FFFFFF")
    save(file, width, 44, title,
         f'<rect x="1" y="1" width="{width - 2}" height="42" rx="21" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
         + label(title, width / 2, 28, 17, color, weight=600))


def door(mode, theme):
    left = [("Web apps", 12), ("Mobile apps", 88), ("Partners", 164), ("AI agents", 296)]
    right = [("Orders API", 12), ("Payments API", 88), ("Stock API", 164), ("MCP servers", 264), ("LLM providers", 332)]
    body = ""
    for index, (_, y) in enumerate(left):
        end = 150 + index * 38
        body += line(f"M222 {y + 26}C280 {y + 26} 280 {end} 338 {end}", theme, delay=index * 1.1)
    for index, (_, y) in enumerate(right):
        start = 130 + index * 34
        body += line(f"M542 {start}C600 {start} 600 {y + 26} 658 {y + 26}", theme, index == 3, None if index == 3 else 0.6 + index * 1.2)
    for index, (title, y) in enumerate(left):
        body += box(2, y, 220, 52, title, theme)
    for index, (title, y) in enumerate(right):
        body += box(658, y, 220, 52, title, theme, dashed=index == 3)
    body += gate(338, 26, 204, 344, theme) + logo(375, 32, 130) + name(440, 186, 28)
    for index, title in enumerate(("Identity", "Rights", "WAF", "Quotas", "Metrics")):
        y = 204 + index * 32
        body += f'<rect x="362" y="{y}" width="156" height="27" rx="13.5" fill="#262B52"/>' + label(title, 440, y + 19.5, 17, "#FFFFFF")
    body += line("M322 412H366", theme, True) + label("Planned", 380, 418, 18, theme["soft"], anchor="start")
    save(f"one-door-{mode}.svg", 880, 430, "Web apps, mobile apps, partners and AI agents reach your APIs and your LLM providers through Soaig", body)


def architecture(mode, theme):
    def arrow(x1, x2, y, delay=None):
        return line(f"M{x1} {y}H{x2 - 9}", theme, delay=delay) + f'<path d="M{x2 - 11} {y - 6}L{x2 - 1} {y}L{x2 - 11} {y + 6}Z" fill="{theme["line"]}"/>'
    body = arrow(222, 310, 48) + arrow(570, 658, 48) + arrow(222, 310, 238, 0) + arrow(570, 658, 238, 1.4)
    body += f'<path d="M440 88V184" fill="none" stroke="{ORANGE}" stroke-width="2.5" stroke-dasharray="7 6"/><path d="M433 182L440 193L447 182Z" fill="{ORANGE}"/>'
    body += label("signed snapshots, over mTLS", 460, 145, 17, theme["soft"], anchor="start")
    body += box(2, 8, 220, 80, "Admin API or YAML", theme, "curl, CLI, Git")
    body += box(310, 8, 260, 80, "Control plane", theme, "REST API, in Go")
    body += box(658, 8, 220, 80, "PostgreSQL", theme, "configuration")
    body += box(2, 198, 220, 80, "Your clients", theme, "apps, partners")
    body += gate(310, 194, 260, 88, theme) + label("Gateways", 440, 234, 22, "#FFFFFF", weight=600) + label("OpenResty and Lua, no database", 440, 260, 15.5, "#C9CDE6")
    body += box(658, 198, 220, 80, "Your APIs", theme, "any HTTP service")
    save(f"architecture-{mode}.svg", 880, 310, "Clients reach your APIs through the gateways. The control plane sends them signed snapshots of the configuration.", body)


def roadmap(mode, theme):
    steps = [("Gateway", "v0.2"), ("AI gateway", "v0.3"), ("WAF, bans", "v0.5"), ("Marketplace", "v0.6"), ("Certificates", "v0.8"), ("Integrations", "v0.10"), ("Mutual TLS", "v0.11"), ("Lighter image", "v0.12"), ("Version 1.0", "Next")]
    body = f'<path d="M50 24H830" stroke="{ORANGE}" stroke-width="3"/>'
    for index, (title, state) in enumerate(steps):
        x = 50 + index * 97.5
        fill = ORANGE if state.startswith("v") else theme["box"]
        body += f'<circle cx="{x}" cy="24" r="10" fill="{fill}" stroke="{ORANGE}" stroke-width="3"/>'
        detail = f"{state}, done" if state.startswith("v") else state
        body += label(title, x, 68, 15, theme["text"], weight=600) + label(detail, x, 94, 15, theme["soft"])
    save(f"roadmap-{mode}.svg", 880, 108, "Gateway and portal v0.2: done. AI gateway v0.3: done. WAF v0.4: done. Protection and costs v0.5: done. Marketplace v0.6: done. Teams and budgets v0.7: done. Certificates and Kubernetes v0.8: done. Integrations v0.9: done. Keys and HTTPS v0.10: done. Mutual TLS and request validation v0.11: done. Lighter image v0.12: done. Version 1.0: next.", body)


banner()
button("button-start.svg", "Get started", 142, primary=True)
button("button-docs.svg", "Documentation", 160)
button("button-discord.svg", "Discord", 104)
for mode, theme in THEMES.items():
    door(mode, theme)
    architecture(mode, theme)
    roadmap(mode, theme)
