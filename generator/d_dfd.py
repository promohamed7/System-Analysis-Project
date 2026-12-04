"""Data flow diagrams (Tutorial 5), Gane & Sarson notation."""
import math
from svg import Diagram

# The context flows: (entity, label, direction)  in = entity -> system
CONTEXT_FLOWS = [
    ("Customer", "Order details", "in"), ("Customer", "Payment", "in"), ("Customer", "Receipt", "out"),
    ("Customer", "Return request", "in"), ("Customer", "Refund", "out"),
    ("Cashier", "Opening cash", "in"), ("Cashier", "Counted cash", "in"), ("Cashier", "Shift report", "out"),
    ("Cashier", "Order decision", "in"), ("Cashier", "Order alert", "out"),
    ("Owner", "Menu and recipe data", "in"), ("Owner", "Stock count", "in"),
    ("Owner", "Reports", "out"), ("Owner", "Low-stock alert", "out"),
    ("Supplier", "Purchase invoice", "in"), ("Supplier", "Supplier payment", "out"),
    ("INBYTE Platform", "Online order", "in"), ("INBYTE Platform", "Order status", "out"),
    ("INBYTE Platform", "Menu and report summary", "out"),
]

# where each context flow goes in Diagram 0
D0_PROCESS = {
    "Order details": "1", "Payment": "1", "Receipt": "1", "Return request": "3", "Refund": "3",
    "Opening cash": "4", "Counted cash": "4", "Shift report": "4", "Order decision": "2", "Order alert": "2",
    "Menu and recipe data": "5", "Stock count": "6", "Reports": "7", "Low-stock alert": "6",
    "Purchase invoice": "6", "Supplier payment": "6", "Online order": "2", "Order status": "2",
    "Menu and report summary": "8",
}


def bundle(d, ent, proc, flows, spacing=26, stagger=0.0, t=0.5, label_dy=-8):
    """Parallel flows between an entity and a process. flows = [(label, 'in'|'out')]."""
    (ax, ay), (bx, by) = d.center(ent), d.center(proc)
    L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L
    nx, ny = -uy, ux
    n = len(flows)
    sa, sb = d.shapes[ent], d.shapes[proc]
    for i, (label, direction) in enumerate(flows):
        off = (i - (n - 1) / 2) * spacing
        oa = (ax + nx * off, ay + ny * off)
        ob = (bx + nx * off, by + ny * off)
        pa = _clip_box(sa, oa, ob)
        pb = _clip_box(sb, ob, oa)
        pts = [pa, pb] if direction == "in" else [pb, pa]
        d.line(pts, end="filled", width=1.4)
        tt = t + (stagger * (1 if i % 2 else -1) if stagger else 0)
        mx = pa[0] + (pb[0] - pa[0]) * tt
        my = pa[1] + (pb[1] - pa[1]) * tt
        d.text(mx, my + label_dy, label, size=11.5, halo=True)


def _clip_box(s, p, toward):
    hw, hh = s["w"] / 2, s["h"] / 2
    cx, cy = s["cx"], s["cy"]
    dx, dy = toward[0] - p[0], toward[1] - p[1]
    best = None
    for t_ in _ray_box(p, (dx, dy), cx - hw, cy - hh, cx + hw, cy + hh):
        best = t_ if best is None else min(best, t_)
    if best is None:
        return p
    return (p[0] + dx * best, p[1] + dy * best)


def _ray_box(p, v, x0, y0, x1, y1):
    """Parameters t>0 where the ray p + t v leaves the box (p is inside)."""
    out = []
    for (pc, vc, lo, hi, other_p, other_v, olo, ohi) in (
            (p[0], v[0], x0, x1, p[1], v[1], y0, y1), (p[1], v[1], y0, y1, p[0], v[0], x0, x1)):
        if abs(vc) < 1e-9:
            continue
        for edge in (lo, hi):
            t = (edge - pc) / vc
            if t > 0:
                o = other_p + other_v * t
                if olo - 0.5 <= o <= ohi + 0.5:
                    out.append(t)
    return out


def context():
    d = Diagram(1160, 760, "DFD context diagram")
    d.process("p0", 580, 380, "0", "INBYTE Café\nSystem", w=230, h=120)
    d.entity("Customer", 110, 380, "Customer", h=130)
    d.entity("INBYTE Platform", 1050, 380, "INBYTE Platform", w=150, h=100)
    d.entity("Owner", 580, 70, "Owner", w=250)
    d.entity("Cashier", 580, 690, "Cashier", w=250)
    d.entity("Supplier", 1050, 690, "Supplier", w=150, h=70)
    by = {}
    for e, lab, dr in CONTEXT_FLOWS:
        by.setdefault(e, []).append((lab, dr))
    bundle(d, "Customer", "p0", by["Customer"], spacing=22)
    bundle(d, "INBYTE Platform", "p0", by["INBYTE Platform"], spacing=26)
    bundle(d, "Owner", "p0", by["Owner"], spacing=52, stagger=0.2, label_dy=0)
    bundle(d, "Cashier", "p0", by["Cashier"], spacing=44, stagger=0.22, label_dy=0)
    bundle(d, "Supplier", "p0", by["Supplier"], spacing=34, stagger=0.12, label_dy=0)
    return d


def dup(d, sid, x, y, label, w=130, h=54):
    """A duplicated external entity: Gane & Sarson mark it with a slash in the corner."""
    d.entity(sid, x, y, label, w=w, h=h)
    x0, y0 = x - w / 2, y - h / 2
    d.front.append(f'<line x1="{x0}" y1="{y0 + 14}" x2="{x0 + 14}" y2="{y0}" stroke="#1d2433" stroke-width="1.6"/>')


def straight(d, a, b, label, both=False, t=0.5, dx=0, dy=-8, anchor="middle"):
    pts = d.route(a, b)
    d.line(pts, end="filled", start="filled" if both else None, width=1.4)
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    d.text(x1 + (x2 - x1) * t + dx, y1 + (y2 - y1) * t + dy, label, size=11.5, halo=True, anchor=anchor)


def diagram0():
    d = Diagram(1400, 1000, "DFD Diagram 0")
    L, M, R, E = 380, 700, 1020, 1300
    # external entities
    d.entity("Customer", 90, 520, "Customer", w=120, h=110)
    dup(d, "Cashier", 90, 840, "Cashier", w=120, h=90)
    dup(d, "Owner", E, 130, "Owner", w=120)
    d.entity("Platform", E, 300, "INBYTE\nPlatform", w=130, h=64)
    dup(d, "Cashier2", E, 480, "Cashier", w=120, h=64)
    d.entity("Supplier", E, 700, "Supplier", w=120, h=64)
    dup(d, "Owner2", E, 880, "Owner", w=120, h=70)
    # processes
    d.process("1", L, 400, "1", "Sell Order", w=150)
    d.process("3", L, 640, "3", "Process Return", w=150)
    d.process("4", L, 840, "4", "Manage Shift", w=150)
    d.process("5", R, 130, "5", "Maintain Menu\nand Recipes", w=150)
    d.process("8", R, 300, "8", "Sync with\nPlatform", w=150)
    d.process("2", R, 480, "2", "Handle Online\nOrder", w=150)
    d.process("6", R, 790, "6", "Manage Stock\nand Purchases", w=150)
    d.process("7", M, 930, "7", "Produce\nReports", w=150, h=78)
    # data stores
    d.store("D1", M, 130, "D1", "Menu", w=190)
    d.store("D6", M, 260, "D6", "Customers", w=190)
    d.store("D2", M, 400, "D2", "Raw Materials", w=190)
    d.store("D3", M, 560, "D3", "Orders", w=190)
    d.store("D4", M, 720, "D4", "Shifts and Drawer", w=190)
    d.store("D5", R, 640, "D5", "Suppliers", w=170)
    W = lambda k, off=0: d.side(k, "w", off)
    Ea = lambda k, off=0: d.side(k, "e", off)

    # context flows (balancing)
    bundle(d, "Customer", "1", [("Order details", "in"), ("Payment", "in"), ("Receipt", "out")], spacing=24, t=0.45)
    bundle(d, "Customer", "3", [("Return request", "in"), ("Refund", "out")], spacing=28, t=0.45)
    bundle(d, "Cashier", "4", [("Opening cash", "in"), ("Counted cash", "in"), ("Shift report", "out")], spacing=24)
    bundle(d, "Owner", "5", [("Menu and recipe data", "in")])
    bundle(d, "Platform", "8", [("Menu and report summary", "out")])
    bundle(d, "Platform", "2", [("Online order", "in"), ("Order status", "out")], spacing=36, t=0.5, stagger=0.14, label_dy=0)
    bundle(d, "Cashier2", "2", [("Order decision", "in"), ("Order alert", "out")], spacing=26)
    bundle(d, "Supplier", "6", [("Purchase invoice", "in"), ("Supplier payment", "out")], spacing=26, t=0.45)
    bundle(d, "Owner2", "6", [("Stock count", "in"), ("Low-stock alert", "out")], spacing=26, t=0.5)
    straight(d, "7", "Owner2", "Reports", t=0.5)

    # process 1
    straight(d, W("D1"), Ea("1", -30), "Product prices", t=0.35, dx=8, dy=-6, anchor="start")
    straight(d, Ea("1", -15), W("D6"), "Customer stamps", both=True, t=0.62, dy=-8)
    straight(d, Ea("1", 0), W("D2"), "Material stock", both=True, t=0.5, dy=-8)
    straight(d, Ea("1", 15), W("D3", -6), "New order", t=0.7, dy=-8)
    straight(d, Ea("1", 30), W("D4", -8), "Cash sale", t=0.8, dx=6, dy=-6, anchor="start")
    # process 3
    straight(d, Ea("3", -25), W("D2", 10), "Restored stock", t=0.3, dx=12, dy=4, anchor="start")
    straight(d, Ea("3", -8), W("D3", 8), "Order record", both=True, t=0.55, dy=14)
    straight(d, Ea("3", 20), W("D4", 6), "Cash refund", t=0.5, dy=14)
    # process 4
    straight(d, Ea("4"), W("D4", 12), "Shift record", both=True, t=0.5, dy=14)
    # process 5
    straight(d, W("5"), Ea("D1"), "Menu record", t=0.5)
    # process 8
    straight(d, Ea("D1", 8), W("8", -20), "Menu", t=0.5)
    d.dflow(Ea("D3", -8), W("8", 20), via=[(880, 552), (880, 320)])
    d.text(888, 430, "Order events", size=11.5, anchor="start", halo=True)
    # process 2
    straight(d, Ea("D1", 14), W("2", -30), "Product prices", t=0.78, dx=-6, dy=-4, anchor="end")
    straight(d, W("2", -5), Ea("D2"), "Material stock", both=True, t=0.42, dy=-8)
    straight(d, W("2", 25), Ea("D3", 6), "Online order record", both=True, t=0.35, dy=14)
    # process 6
    straight(d, W("6", -20), Ea("D2", 10), "Material stock", both=True, t=0.25, dy=-8)
    d.dflow(d.side("6", "n"), d.side("D5", "s"), both=True)
    d.text(R + 8, 700, "Supplier balance", size=11.5, anchor="start", halo=True)
    # process 7
    d.dflow(d.side("D4", "s"), d.side("7", "n"))
    d.text(M + 8, 806, "Shift totals", size=11.5, anchor="start", halo=True)
    d.dflow(W("D3", 8), W("7"), via=[(580, 568), (580, 930)])
    d.text(572, 880, "Sales data", size=11.5, anchor="end", halo=True)
    return d


def child1():
    d = Diagram(1280, 680, "DFD child diagram of process 1")
    d.entity("Customer", 90, 360, "Customer", w=120)
    d.process("11", 320, 260, "1.1", "Build Order")
    d.process("12", 560, 260, "1.2", "Calculate\nTotal")
    d.process("13", 800, 260, "1.3", "Take Payment")
    d.process("14", 800, 500, "1.4", "Deduct Stock")
    d.process("15", 560, 500, "1.5", "Record Order")
    d.process("16", 320, 500, "1.6", "Print Receipt")
    d.store("D1", 440, 80, "D1", "Menu", w=170)
    d.store("D4", 1060, 140, "D4", "Shifts and Drawer", w=210)
    d.store("D2", 1090, 500, "D2", "Raw Materials", w=190)
    d.store("D3", 470, 640, "D3", "Orders", w=160)
    d.store("D6", 740, 640, "D6", "Customers", w=170)
    F = d.dflow
    F("Customer", "11", "Order details", label_dy=-8)
    F("Customer", "13", "Payment", via=[(90, 150), (800, 150)], label_seg=1, label_dx=-160, label_dy=-8)
    F("16", "Customer", "Receipt", label_dy=12)
    F("D1", "11", "Product prices", label_dx=-48, label_dy=0)
    F("D1", "12", "Product prices", label_dx=48, label_dy=0)
    F("11", "12", "Order lines", label_dy=-8)
    F("12", "13", "Priced order", label_dy=-8)
    F("13", "D4", "Cash sale", label_dx=-10, label_dy=-6)
    F("13", "14", "Paid order", label_dx=40, label_dy=0)
    F("14", "D2", "Material stock", both=True, label_dy=-8)
    F("14", "15", "Confirmed order", label_dy=-8)
    F("15", "D3", "New order", label_dx=-36, label_dy=0)
    F("15", "D6", "Customer stamps", both=True, label_dx=56, label_dy=0)
    F("15", "16", "Saved order", label_dy=-8)
    return d


ALL = [
    ("context", context, "Context diagram: the whole system is one process (0). Five external entities and the major data flows; no data stores."),
    ("d0", diagram0, "Diagram 0: process 0 exploded into 8 major processes and 6 data stores. Every context flow appears again (balancing). Cashier and Owner are drawn twice to avoid long crossing lines (slash in the corner)."),
    ("child1", child1, "Child diagram of process 1 Sell Order: processes 1.1 to 1.6 are primitive. Same outside flows as process 1 in Diagram 0."),
]
