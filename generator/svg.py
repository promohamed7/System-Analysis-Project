"""Small SVG toolkit used to draw the UML and DFD figures.

Every diagram is placed by hand (coordinates in the content files), so the
pictures stay exactly as drawn in the tutorials: use case diagrams, class
diagrams, activity diagrams with swimlanes, Gane & Sarson DFDs, sequence and
collaboration diagrams.
"""
import html
import math

INK = "#1d2433"
SOFT = "#5b6475"
ACCENT = "#b7862b"      # gold tags, like the tutorials
FILL_UC = "#eef3fb"
FILL_CLASS = "#fffdf6"
FILL_ACTION = "#eef6f1"
FILL_PROC = "#f2f0fb"
FILL_ENT = "#e9edf5"
FILL_STORE = "#fbf6ea"
FILL_LANE = "#f7f8fb"

DEFS = """<defs>
<marker id="m-filled" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,1 L11,6 L0,11 z" fill="#1d2433"/></marker>
<marker id="m-open" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0.5 L11,6 L0,11.5" fill="none" stroke="#1d2433" stroke-width="1.4"/></marker>
<marker id="m-tri" viewBox="0 0 16 16" refX="15" refY="8" markerWidth="17" markerHeight="17" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M1,1 L15,8 L1,15 z" fill="#ffffff" stroke="#1d2433" stroke-width="1.4"/></marker>
<marker id="m-dfill" viewBox="0 0 22 12" refX="21" refY="6" markerWidth="22" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M1,6 L11,1 L21,6 L11,11 z" fill="#1d2433" stroke="#1d2433" stroke-width="1"/></marker>
<marker id="m-dhollow" viewBox="0 0 22 12" refX="21" refY="6" markerWidth="22" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M1,6 L11,1 L21,6 L11,11 z" fill="#ffffff" stroke="#1d2433" stroke-width="1.2"/></marker>
</defs>"""


def esc(s):
    return html.escape(str(s), quote=True)


class Diagram:
    def __init__(self, w, h, title=""):
        self.w, self.h, self.title = w, h, title
        self.back = []    # drawn first (lanes, boundaries, fragments)
        self.mid = []     # lines
        self.front = []   # shapes and text
        self.shapes = {}

    # ------------------------------------------------------------ output
    def render(self, min_width=None):
        mw = min_width if min_width is not None else int(self.w * 0.72)
        return (f'<svg class="uml" viewBox="0 0 {self.w} {self.h}" '
                f'style="min-width:{mw}px" xmlns="http://www.w3.org/2000/svg" '
                f'role="img" aria-label="{esc(self.title)}">'
                f'<title>{esc(self.title)}</title>{DEFS}'
                f'<rect x="0" y="0" width="{self.w}" height="{self.h}" fill="#ffffff"/>'
                + "".join(self.back) + "".join(self.mid) + "".join(self.front)
                + "</svg>")

    # ------------------------------------------------------------ text
    def text(self, x, y, s, size=13, anchor="middle", weight="normal",
             color=INK, italic=False, layer="front", lh=1.22, cls="", halo=False,
             underline=False):
        lines = str(s).split("\n")
        n = len(lines)
        step = size * lh
        y0 = y - (n - 1) * step / 2 + size * 0.35
        style = ""
        if italic:
            style += "font-style:italic;"
        if underline:
            style += "text-decoration:underline;"
        halo_attr = ' paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"' if halo else ""
        parts = []
        for i, ln in enumerate(lines):
            parts.append(f'<tspan x="{x:.1f}" y="{y0 + i * step:.1f}">{esc(ln)}</tspan>')
        el = (f'<text font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
              f'fill="{color}" style="{style}"{halo_attr} class="{cls}">' + "".join(parts) + "</text>")
        getattr(self, layer).append(el)

    def tag(self, x, y, s, layer="front"):
        """Gold step tag, as used in the tutorials (1, 2a, R3 ...)."""
        w = max(18, 7.5 * len(str(s)) + 8)
        getattr(self, layer).append(
            f'<rect x="{x - w / 2:.1f}" y="{y - 9:.1f}" width="{w:.1f}" height="18" rx="9" fill="{ACCENT}"/>')
        self.text(x, y, s, size=10.5, weight="bold", color="#ffffff", layer=layer)

    # ------------------------------------------------------------ geometry
    def reg(self, sid, kind, cx, cy, w, h):
        if sid:
            self.shapes[sid] = dict(kind=kind, cx=cx, cy=cy, w=w, h=h)

    def center(self, a):
        if isinstance(a, tuple):
            return a
        s = self.shapes[a]
        return (s["cx"], s["cy"])

    def side(self, a, which, offset=0):
        """A point on a side of a shape: n, s, e, w (offset along the side)."""
        s = self.shapes[a]
        cx, cy, hw, hh = s["cx"], s["cy"], s["w"] / 2, s["h"] / 2
        return {"n": (cx + offset, cy - hh), "s": (cx + offset, cy + hh),
                "e": (cx + hw, cy + offset), "w": (cx - hw, cy + offset)}[which]

    def clip(self, a, toward):
        """Boundary point of shape a on the line from its centre to `toward`."""
        if isinstance(a, tuple):
            return a
        s = self.shapes[a]
        cx, cy = s["cx"], s["cy"]
        dx, dy = toward[0] - cx, toward[1] - cy
        if abs(dx) < 1e-9 and abs(dy) < 1e-9:
            return (cx, cy)
        hw, hh = s["w"] / 2, s["h"] / 2
        k = s["kind"]
        if k == "ellipse":
            t = 1 / math.sqrt((dx / hw) ** 2 + (dy / hh) ** 2)
        elif k == "diamond":
            t = 1 / (abs(dx) / hw + abs(dy) / hh)
        elif k == "circle":
            t = hw / math.hypot(dx, dy)
        else:
            tx = hw / abs(dx) if abs(dx) > 1e-9 else float("inf")
            ty = hh / abs(dy) if abs(dy) > 1e-9 else float("inf")
            t = min(tx, ty)
        return (cx + dx * t, cy + dy * t)

    def route(self, a, b, via=None):
        via = list(via or [])
        ca, cb = self.center(a), self.center(b)
        first_target = via[0] if via else cb
        last_source = via[-1] if via else ca
        pa = self.clip(a, first_target)
        pb = self.clip(b, last_source)
        return [pa] + via + [pb]

    # ------------------------------------------------------------ lines
    def line(self, pts, dashed=False, end=None, start=None, width=1.4,
             color=INK, label=None, label_seg=None, label_dx=0, label_dy=-9,
             label_size=12, label_italic=False, label_anchor="middle", label_color=INK):
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        attrs = f'fill="none" stroke="{color}" stroke-width="{width}"'
        if dashed:
            attrs += ' stroke-dasharray="7 5"'
        if end:
            attrs += f' marker-end="url(#m-{end})"'
        if start:
            attrs += f' marker-start="url(#m-{start})"'
        self.mid.append(f'<path d="{d}" {attrs}/>')
        if label:
            if label_seg is None:
                lens = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
                label_seg = lens.index(max(lens))
            (x1, y1), (x2, y2) = pts[label_seg], pts[label_seg + 1]
            mx, my = (x1 + x2) / 2 + label_dx, (y1 + y2) / 2 + label_dy
            self.text(mx, my, label, size=label_size, italic=label_italic, halo=True,
                      anchor=label_anchor, color=label_color)
        return pts

    def connect(self, a, b, via=None, **kw):
        return self.line(self.route(a, b, via), **kw)

    # ------------------------------------------------------------ frames
    def frame(self, x, y, w, h, title, sub=None):
        """System boundary (use case) or a titled frame."""
        self.back.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" '
                         f'fill="#fcfdff" stroke="{INK}" stroke-width="1.6"/>')
        self.text(x + 14, y + 20, title, size=15, anchor="start", weight="bold", layer="back")
        if sub:
            self.text(x + 14, y + 38, sub, size=11.5, anchor="start", color=SOFT, layer="back")

    # ================================================================ USE CASE
    def actor(self, sid, x, y, name, note=None):
        s = INK
        self.front.append(
            f'<g stroke="{s}" stroke-width="1.8" fill="none" stroke-linecap="round">'
            f'<circle cx="{x}" cy="{y - 26}" r="10" fill="#ffffff"/>'
            f'<line x1="{x}" y1="{y - 16}" x2="{x}" y2="{y + 8}"/>'
            f'<line x1="{x - 16}" y1="{y - 6}" x2="{x + 16}" y2="{y - 6}"/>'
            f'<line x1="{x}" y1="{y + 8}" x2="{x - 13}" y2="{y + 28}"/>'
            f'<line x1="{x}" y1="{y + 8}" x2="{x + 13}" y2="{y + 28}"/></g>')
        self.text(x, y + 44, name, size=13.5, weight="bold")
        if note:
            self.text(x, y + 61, note, size=10.5, color=SOFT)
        self.reg(sid, "rect", x, y, 44, 78)

    def system_actor(self, sid, x, y, name, w=150, h=56, stereo="«system»"):
        self.front.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="4" '
                          f'fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
        self.text(x, y - 9, stereo, size=11, color=SOFT)
        self.text(x, y + 10, name, size=13, weight="bold")
        self.reg(sid, "rect", x, y, w, h)

    def usecase(self, sid, x, y, name, uid=None, w=172, h=58, fill=FILL_UC):
        self.front.append(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="{fill}" '
                          f'stroke="{INK}" stroke-width="1.5"/>')
        if uid:
            self.text(x, y - h / 2 + 12, uid, size=9.5, color=ACCENT, weight="bold")
            self.text(x, y + 5, name, size=12.5)
        else:
            self.text(x, y, name, size=12.5)
        self.reg(sid, "ellipse", x, y, w, h)

    def assoc(self, a, b, via=None):
        self.connect(a, b, via, width=1.5)

    def include(self, base, inc, via=None, **kw):
        self.connect(base, inc, via, dashed=True, end="open", label="«include»",
                     label_size=11.5, **kw)

    def extend(self, ext, base, via=None, **kw):
        self.connect(ext, base, via, dashed=True, end="open", label="«extend»",
                     label_size=11.5, **kw)

    def generalize(self, child, parent, via=None):
        self.connect(child, parent, via, end="tri", width=1.5)

    # ================================================================ CLASSES
    def classbox(self, sid, x, y, name, attrs=(), ops=(), w=None, stereo=None, fill=FILL_CLASS):
        cw = 7.2
        longest = max([len(name) * 8.2] + [len(a) * cw for a in attrs] + [len(o) * cw for o in ops])
        w = w or max(120, longest + 24)
        hn = 30 if not stereo else 44
        ha = 10 + 17 * max(1, len(attrs))
        ho = (10 + 17 * len(ops)) if ops else 0
        h = hn + ha + ho
        self.front.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
                          f'stroke="{INK}" stroke-width="1.5"/>')
        self.front.append(f'<rect x="{x}" y="{y}" width="{w}" height="{hn}" fill="#f3ead2" '
                          f'stroke="{INK}" stroke-width="1.5"/>')
        if stereo:
            self.text(x + w / 2, y + 14, stereo, size=10.5, color=SOFT)
            self.text(x + w / 2, y + 31, name, size=14, weight="bold")
        else:
            self.text(x + w / 2, y + hn / 2, name, size=14, weight="bold")
        for i, a in enumerate(attrs):
            self.text(x + 9, y + hn + 13 + 17 * i, a, size=12, anchor="start")
        if ops:
            yo = y + hn + ha
            self.front.append(f'<line x1="{x}" y1="{yo}" x2="{x + w}" y2="{yo}" stroke="{INK}" stroke-width="1.2"/>')
            for i, o in enumerate(ops):
                self.text(x + 9, yo + 13 + 17 * i, o, size=12, anchor="start", color="#2d3b5a")
        self.reg(sid, "rect", x + w / 2, y + h / 2, w, h)
        return (x, y, w, h)

    def _mult(self, p_end, p_next, text, flip=False):
        dx, dy = p_next[0] - p_end[0], p_next[1] - p_end[1]
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        if flip:
            nx, ny = -nx, -ny
        px = p_end[0] + ux * 18 + nx * 11
        py = p_end[1] + uy * 18 + ny * 11
        self.text(px, py, text, size=12, weight="bold", color="#7a4f06", halo=True)

    def relate(self, a, b, name=None, ma=None, mb=None, via=None, kind="assoc",
               name_dx=0, name_dy=-9, name_seg=None, flip_a=False, flip_b=False):
        """Association between classes.

        kind: assoc | composition (filled diamond at a) | aggregation (hollow
        diamond at a) | inherit (a is child, triangle at b) | dashed (association
        class link).
        """
        pts = self.route(a, b, via)
        kw = dict(width=1.4)
        if kind == "composition":
            kw["start"] = "dfill"
        elif kind == "aggregation":
            kw["start"] = "dhollow"
        elif kind == "inherit":
            kw["end"] = "tri"
        elif kind == "dashed":
            kw["dashed"] = True
        self.line(pts, label=name, label_dx=name_dx, label_dy=name_dy,
                  label_seg=name_seg, label_italic=False, label_color="#2d3b5a", **kw)
        if ma:
            self._mult(pts[0], pts[1], ma, flip=flip_a)
        if mb:
            self._mult(pts[-1], pts[-2], mb, flip=flip_b)
        return pts

    # ================================================================ ACTIVITY
    def lanes(self, x, y, w, lanes, head=118):
        """Horizontal swimlanes: lanes = [(name, height), ...]."""
        yy = y
        for i, (name, h) in enumerate(lanes):
            fill = FILL_LANE if i % 2 == 0 else "#ffffff"
            self.back.append(f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="{fill}" '
                             f'stroke="{INK}" stroke-width="1.3"/>')
            self.back.append(f'<rect x="{x}" y="{yy}" width="{head}" height="{h}" fill="#e4e9f3" '
                             f'stroke="{INK}" stroke-width="1.3"/>')
            self.text(x + head / 2, yy + h / 2, name, size=13, weight="bold", layer="back")
            yy += h

    def vlanes(self, x, y, h, lanes, head=40):
        """Vertical swimlanes (flow runs down the page): lanes = [(name, width), ...]."""
        xx = x
        for i, (name, w) in enumerate(lanes):
            fill = FILL_LANE if i % 2 == 0 else "#ffffff"
            self.back.append(f'<rect x="{xx}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
                             f'stroke="{INK}" stroke-width="1.3"/>')
            self.back.append(f'<rect x="{xx}" y="{y}" width="{w}" height="{head}" fill="#e4e9f3" '
                             f'stroke="{INK}" stroke-width="1.3"/>')
            self.text(xx + w / 2, y + head / 2, name, size=14, weight="bold", layer="back")
            xx += w

    def initial(self, sid, x, y):
        self.front.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{INK}"/>')
        self.reg(sid, "circle", x, y, 20, 20)

    def final(self, sid, x, y):
        self.front.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>'
                          f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>')
        self.reg(sid, "circle", x, y, 24, 24)

    def flow_final(self, sid, x, y):
        r = 11
        k = r * 0.7071
        self.front.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>'
                          f'<line x1="{x - k}" y1="{y - k}" x2="{x + k}" y2="{y + k}" stroke="{INK}" stroke-width="1.6"/>'
                          f'<line x1="{x - k}" y1="{y + k}" x2="{x + k}" y2="{y - k}" stroke="{INK}" stroke-width="1.6"/>')
        self.reg(sid, "circle", x, y, 22, 22)

    def action(self, sid, x, y, label, w=132, h=50, step=None):
        self.front.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="14" '
                          f'fill="{FILL_ACTION}" stroke="{INK}" stroke-width="1.5"/>')
        self.text(x, y, label, size=12)
        if step:
            self.tag(x - w / 2 + 4, y - h / 2 - 1, step)
        self.reg(sid, "rect", x, y, w, h)

    def decision(self, sid, x, y, s=18):
        self.front.append(f'<path d="M{x},{y - s} L{x + s},{y} L{x},{y + s} L{x - s},{y} z" '
                          f'fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
        self.reg(sid, "diamond", x, y, 2 * s, 2 * s)

    def bar(self, sid, x, y, length=90, vertical=True):
        if vertical:
            self.front.append(f'<rect x="{x - 3.5}" y="{y - length / 2}" width="7" height="{length}" fill="{INK}"/>')
            self.reg(sid, "rect", x, y, 7, length)
        else:
            self.front.append(f'<rect x="{x - length / 2}" y="{y - 3.5}" width="{length}" height="7" fill="{INK}"/>')
            self.reg(sid, "rect", x, y, length, 7)

    def flow(self, a, b, via=None, guard=None, **kw):
        kw.setdefault("label_size", 11.5)
        kw.setdefault("label_color", "#7a4f06")
        return self.connect(a, b, via, end="filled", width=1.4, label=guard, **kw)

    # ================================================================ DFD
    def process(self, sid, x, y, num, label, w=150, h=84):
        self.front.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="12" '
                          f'fill="{FILL_PROC}" stroke="{INK}" stroke-width="1.6"/>')
        self.front.append(f'<line x1="{x - w / 2}" y1="{y - h / 2 + 24}" x2="{x + w / 2}" y2="{y - h / 2 + 24}" '
                          f'stroke="{INK}" stroke-width="1.2"/>')
        self.text(x, y - h / 2 + 12.5, num, size=12.5, weight="bold")
        self.text(x, y + 12, label, size=12.5)
        self.reg(sid, "rect", x, y, w, h)

    def entity(self, sid, x, y, label, w=130, h=54):
        self.front.append(f'<rect x="{x - w / 2 + 5}" y="{y - h / 2 + 5}" width="{w}" height="{h}" fill="#c9d1e0"/>')
        self.front.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" '
                          f'fill="{FILL_ENT}" stroke="{INK}" stroke-width="1.6"/>')
        self.text(x, y, label, size=13, weight="bold")
        self.reg(sid, "rect", x, y, w, h)

    def store(self, sid, x, y, dnum, label, w=190, h=36):
        x0, y0 = x - w / 2, y - h / 2
        self.front.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{FILL_STORE}" stroke="none"/>')
        self.front.append(f'<path d="M{x0 + w},{y0} L{x0},{y0} L{x0},{y0 + h} L{x0 + w},{y0 + h}" '
                          f'fill="none" stroke="{INK}" stroke-width="1.6"/>')
        self.front.append(f'<line x1="{x0 + 40}" y1="{y0}" x2="{x0 + 40}" y2="{y0 + h}" stroke="{INK}" stroke-width="1.4"/>')
        self.text(x0 + 20, y, dnum, size=12.5, weight="bold")
        self.text(x0 + 40 + (w - 40) / 2, y, label, size=12.5)
        self.reg(sid, "rect", x, y, w, h)

    def dflow(self, a, b, label=None, via=None, both=False, **kw):
        kw.setdefault("label_size", 11.5)
        return self.connect(a, b, via, end="filled", start="filled" if both else None,
                            width=1.4, label=label, **kw)

    # ================================================================ COLLABORATION
    def obj(self, sid, x, y, label, w=None, h=40):
        w = w or max(110, len(label) * 8 + 24)
        self.front.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" '
                          f'fill="{FILL_CLASS}" stroke="{INK}" stroke-width="1.5"/>')
        self.text(x, y, label, size=13, weight="bold")
        self.reg(sid, "rect", x, y, w, h)

    def link_msgs(self, a, b, msgs, side=1, offset=16, at=0.5, anchor=None, via=None):
        """Draw a link and its numbered messages with a small direction arrow.

        msgs = [(text, 'ab' | 'ba')]
        """
        pts = self.connect(a, b, via, width=1.5)
        (x1, y1), (x2, y2) = pts[0], pts[-1]
        if via:
            (x1, y1), (x2, y2) = pts[len(pts) // 2 - 1], pts[len(pts) // 2]
        mx, my = x1 + (x2 - x1) * at, y1 + (y2 - y1) * at
        L = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = -uy * side, ux * side
        bx, by = mx + nx * offset, my + ny * offset
        if anchor is None:
            anchor = "start" if nx > 0.3 else ("end" if nx < -0.3 else "middle")
        for i, (t, d) in enumerate(msgs):
            yy = by + (i * 17 if ny >= 0 else -(len(msgs) - 1 - i) * 17)
            sx, sy = (ux, uy) if d == "ab" else (-ux, -uy)
            ax, ay = bx - sx * 14, yy - sy * 14
            if anchor == "start":
                arrow_x = bx + 6
                tx = bx + 30
            elif anchor == "end":
                arrow_x = bx - 22
                tx = bx - 30
            else:
                arrow_x = bx - 8 - len(t) * 3.4 - 12
                tx = bx
            cx, cy = arrow_x, yy - 4
            self.front.append(
                f'<line x1="{cx - sx * 9:.1f}" y1="{cy - sy * 9:.1f}" x2="{cx + sx * 9:.1f}" y2="{cy + sy * 9:.1f}" '
                f'stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#m-filled)"/>')
            self.text(tx, yy - 4, t, size=12, anchor=anchor, halo=True, color="#2d3b5a")
        return pts


# ==================================================================== SEQUENCE
class Sequence:
    """Sequence diagram builder: time runs down the page."""

    def __init__(self, title, parts, w, top=30, head_h=40, gap=40):
        # parts: list of (id, label, kind, x)   kind: actor | object
        self.d = Diagram(w, 100, title)
        self.parts = {}
        self.order = []
        self.top = top
        self.head_h = head_h
        self.y = top + head_h + 24
        self.gap = gap
        self.act = {}        # id -> list of open activation start y
        self.acts = []       # finished activations (id, depth, y1, y2)
        self.created = {}
        self.destroyed = {}
        self.frags = []
        self.frag_stack = []
        for pid, label, kind, x in parts:
            self.parts[pid] = dict(label=label, kind=kind, x=x, start=None)
            self.order.append(pid)
            self.act[pid] = []
        if any(k == "actor" for _, _, k, _ in parts):
            self.y = top + 104

    def px(self, pid):
        return self.parts[pid]["x"]

    def edge(self, pid, toward_x):
        depth = len(self.act[pid])
        x = self.px(pid)
        if depth == 0:
            return x
        off = 6 + (depth - 1) * 5
        return x + off if toward_x > x else x - off + (depth - 1) * 0

    def step(self, dy=None):
        self.y += dy if dy is not None else self.gap

    def activate(self, pid):
        self.act[pid].append(self.y - 6)

    def deactivate(self, pid, extra=8):
        y1 = self.act[pid].pop()
        self.acts.append((pid, len(self.act[pid]), y1, self.y + extra))

    def _msg(self, frm, to, label, kind, tag=None):
        d = self.d
        x1 = self.edge(frm, self.px(to))
        x2 = self.edge(to, self.px(frm))
        if kind == "create":
            # arrow ends at the head of the new object
            hw = self.parts[to]["w"] / 2
            x2 = self.px(to) - hw if self.px(to) > x1 else self.px(to) + hw
        y = self.y
        if kind == "call":
            d.line([(x1, y), (x2, y)], end="filled", width=1.4)
        elif kind == "send":
            d.line([(x1, y), (x2, y)], end="open", width=1.4)
        elif kind in ("return", "create"):
            d.line([(x1, y), (x2, y)], end="open", dashed=True, width=1.3)
        mid = (x1 + x2) / 2
        d.text(mid, y - 9, label, size=12, halo=True,
               color=INK if kind != "return" else "#3b4a68", italic=(kind == "return"))
        if tag:
            tx = min(x1, x2) - 16 if min(x1, x2) > 40 else min(x1, x2) + 16
            d.tag(tx, y, tag)

    def call(self, frm, to, label, tag=None, activate=True):
        self._msg(frm, to, label, "call", tag)
        if activate:
            self.activate(to)
        self.step()

    def send(self, frm, to, label, tag=None):
        self._msg(frm, to, label, "send", tag)
        self.step()

    def ret(self, frm, to, label, tag=None, deactivate=True):
        if deactivate and self.act[frm]:
            self.deactivate(frm, extra=0)
        self._msg(frm, to, label, "return", tag)
        self.step()

    def self_call(self, pid, label, tag=None):
        d = self.d
        x = self.edge(pid, 1e9)
        y = self.y
        d.line([(x, y), (x + 36, y), (x + 36, y + 22), (x + 6, y + 22)], end="filled", width=1.4)
        d.text(x + 44, y + 4, label, size=12, anchor="start", halo=True)
        if tag:
            d.tag(x + 44 + len(label) * 6.6 + 16, y + 4, tag)
        self.acts.append((pid, len(self.act[pid]) + 0.6, y + 16, y + 34))
        self.step(self.gap + 14)

    def create(self, frm, to, label, tag=None):
        p = self.parts[to]
        p["w"] = max(110, len(p["label"]) * 8 + 26)
        p["start"] = self.y
        self._msg(frm, to, label, "create", tag)
        self.step(self.head_h / 2 + 18)

    def destroy(self, pid):
        self.destroyed[pid] = self.y

    def note(self, x, text, w=220):
        d = self.d
        lines = text.count("\n") + 1
        h = 16 * lines + 12
        d.front.append(f'<path d="M{x},{self.y - 8} h{w - 12} l12,12 v{h - 12} h-{w} z" fill="#fff8e1" '
                       f'stroke="{ACCENT}" stroke-width="1.2"/>')
        d.text(x + w / 2, self.y - 8 + h / 2, text, size=11.5, color="#5a4510")
        self.step(h + 10)

    # fragments -----------------------------------------------------------
    def frag(self, op, guard, x1, x2):
        self.step(6)
        f = dict(op=op, x1=x1, x2=x2, y1=self.y - 22, guards=[(self.y - 6, guard)], seps=[])
        self.frag_stack.append(f)
        self.step(18)

    def frag_else(self, guard):
        f = self.frag_stack[-1]
        f["seps"].append(self.y - 22)
        f["guards"].append((self.y - 6, guard))
        self.step(12)

    def frag_end(self):
        f = self.frag_stack.pop()
        f["y2"] = self.y - 18
        self.frags.append(f)
        self.step(14)

    # render --------------------------------------------------------------
    def render(self, min_width=None):
        d = self.d
        bottom = self.y + 10
        d.h = bottom + 20
        # fragments
        for f in self.frags:
            x1, x2, y1, y2 = f["x1"], f["x2"], f["y1"], f["y2"]
            d.back.append(f'<rect x="{x1}" y="{y1}" width="{x2 - x1}" height="{y2 - y1}" fill="#fbfcfe" '
                          f'stroke="{INK}" stroke-width="1.3"/>')
            tw = 16 + len(f["op"]) * 8
            d.back.append(f'<path d="M{x1},{y1} h{tw} v12 l-8,8 h-{tw - 8} z" fill="#e4e9f3" stroke="{INK}" stroke-width="1.2"/>')
            d.text(x1 + tw / 2 - 3, y1 + 10, f["op"], size=12, weight="bold", layer="back")
            for gy, g in f["guards"]:
                d.text(x1 + tw + 10, gy - 4, g, size=11.5, anchor="start", color="#7a4f06", layer="back")
            for sy in f["seps"]:
                d.back.append(f'<line x1="{x1}" y1="{sy}" x2="{x2}" y2="{sy}" stroke="{INK}" '
                              f'stroke-width="1.2" stroke-dasharray="7 5"/>')
        # lifelines and heads
        for pid in self.order:
            p = self.parts[pid]
            x = p["x"]
            hy = p["start"] if p["start"] is not None else self.top
            if p["start"] is not None:
                hy = p["start"] - self.head_h / 2
            end = self.destroyed.get(pid, bottom)
            ly = hy + (78 if p["kind"] == "actor" else self.head_h)
            d.back.append(f'<line x1="{x}" y1="{ly}" x2="{x}" y2="{end}" stroke="{SOFT}" '
                          f'stroke-width="1.3" stroke-dasharray="6 5"/>')
            if pid in self.destroyed:
                yy = self.destroyed[pid]
                d.front.append(f'<path d="M{x - 9},{yy - 9} L{x + 9},{yy + 9} M{x - 9},{yy + 9} L{x + 9},{yy - 9}" '
                               f'stroke="{INK}" stroke-width="2"/>')
            if p["kind"] == "actor":
                d.actor(None, x, hy + 14, p["label"])
            else:
                w = p.get("w") or max(110, len(p["label"]) * 8 + 26)
                d.front.append(f'<rect x="{x - w / 2}" y="{hy}" width="{w}" height="{self.head_h}" '
                               f'fill="{FILL_CLASS}" stroke="{INK}" stroke-width="1.5"/>')
                d.text(x, hy + self.head_h / 2, p["label"], size=13, weight="bold")
        for pid, depth, y1, y2 in self.acts:
            x = self.px(pid) - 5 + depth * 5
            d.mid.insert(0, f'<rect x="{x}" y="{y1}" width="10" height="{y2 - y1}" fill="#ffffff" '
                            f'stroke="{INK}" stroke-width="1.3"/>')
        return d.render(min_width)
