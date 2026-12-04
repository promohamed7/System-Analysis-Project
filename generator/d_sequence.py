"""Sequence and collaboration diagrams (Tutorial 6)."""
from svg import Diagram, Sequence


def ssd_sell():
    s = Sequence("SSD: Sell Counter Order", [("c", "Cashier", "actor", 120), ("sys", ": System", "object", 620)], 900)
    s.activate("sys")
    s.frag("loop", "[for each product]", 40, 860)
    s.call("c", "sys", "addItem(productId, size, modifiers, qty)", tag="1", activate=False)
    s.ret("sys", "c", "line price, order total", deactivate=False, tag="3")
    s.frag_end()
    s.call("c", "sys", "setOrderType(type, tableNo)", tag="2", activate=False)
    s.frag("opt", "[customer has a coupon or a reward]", 40, 860)
    s.call("c", "sys", "applyPromotion(code)", tag="1a", activate=False)
    s.ret("sys", "c", "new total", deactivate=False)
    s.frag_end()
    s.call("c", "sys", "checkout(payments)", tag="4", activate=False)
    s.frag("alt", "[paid ≥ total and enough stock]", 40, 860)
    s.ret("sys", "c", "receipt, change", deactivate=False, tag="8")
    s.frag_else("[paid < total]")
    s.ret("sys", "c", "missing amount", deactivate=False, tag="5a")
    s.frag_else("[paid ≥ total and stock short]")
    s.ret("sys", "c", "shortage list (nothing saved)", deactivate=False, tag="6a")
    s.frag_end()
    s.deactivate("sys")
    return s


def sd_sell_objects():
    parts = [("c", "Cashier", "actor", 80), ("h", ": CheckoutHandler", "object", 260), ("s", "s : Shift", "object", 440),
             ("o", ": Order", "object", 600), ("p", "p : Product", "object", 760), ("m", "m : RawMaterial", "object", 920),
             ("pay", ": Payment", "object", 1080), ("q", ": PrintQueue", "object", 1230)]
    s = Sequence("Sequence diagram: Sell Counter Order with objects", parts, 1320)
    s.call("c", "h", "checkout(items, type, payments)", tag="1")
    s.call("h", "s", "isOpen()")
    s.ret("s", "h", "true")
    s.create("h", "o", "«create» new(items, type)")
    s.call("h", "o", "calculateTotal()", tag="3")
    s.frag("loop", "[for each item]", 560, 840)
    s.call("o", "p", "getPrice(size, modifiers)")
    s.ret("p", "o", "unit price")
    s.frag_end()
    s.ret("o", "h", "total")
    s.self_call("h", "checkPayment(total, payments)", tag="5")
    s.frag("loop", "[for each recipe line]", 220, 1000)
    s.call("h", "m", "deduct(qty)", tag="6")
    s.ret("m", "h", "balanceAfter")
    s.frag_end()
    s.create("h", "pay", "«create» new(method, amount)")
    s.call("h", "s", "addSale(order)", tag="7")
    s.ret("s", "h", "saved")
    s.send("h", "q", "print(receipt, ticket)", tag="8")
    s.ret("h", "c", "receipt, change")
    return s


def ssd_incoming():
    parts = [("pl", ": INBYTE Platform", "object", 120), ("sys", ": System", "object", 470), ("c", "Cashier", "actor", 820)]
    s = Sequence("SSD: Handle Incoming Order", parts, 940)
    s.activate("sys")
    s.call("pl", "sys", "newOrder(orderData)", tag="1", activate=False)
    s.ret("sys", "pl", "received", deactivate=False)
    s.send("sys", "c", "newOrderAlert(orderNo)", tag="1")
    s.call("c", "sys", "openOrder(orderId)", tag="2", activate=False)
    s.ret("sys", "c", "order details, total", deactivate=False, tag="3")
    s.frag("alt", "[cashier accepts and stock is enough]", 30, 905)
    s.call("c", "sys", "acceptOrder(orderId)", tag="4", activate=False)
    s.ret("sys", "c", "accepted, ticket printed", deactivate=False, tag="6")
    s.send("sys", "pl", "orderStatus(ACCEPTED)", tag="7")
    s.frag_else("[cashier accepts and stock is short]")
    s.call("c", "sys", "acceptOrder(orderId)", activate=False)
    s.ret("sys", "c", "shortage list", deactivate=False, tag="5a")
    s.frag_else("[cashier rejects]")
    s.call("c", "sys", "rejectOrder(orderId, reason)", tag="4a", activate=False)
    s.ret("sys", "c", "rejected", deactivate=False)
    s.send("sys", "pl", "orderStatus(REJECTED, reason)", tag="7")
    s.frag_end()
    s.deactivate("sys")
    return s


def sd_incoming_objects():
    parts = [("c", "Cashier", "actor", 80), ("h", ": OrderHandler", "object", 270), ("o", "o : Order", "object", 450),
             ("m", "m : RawMaterial", "object", 630), ("q", ": PrintQueue", "object", 800), ("e", ": SyncEvent", "object", 960)]
    s = Sequence("Sequence diagram: Handle Incoming Order (accept) with objects", parts, 1060)
    s.call("c", "h", "acceptOrder(orderId)", tag="4")
    s.call("h", "o", "getStatus()")
    s.ret("o", "h", "PENDING")
    s.call("h", "o", "calculateTotal()", tag="3")
    s.ret("o", "h", "total")
    s.frag("loop", "[for each recipe line, only if not deducted before]", 230, 700)
    s.call("h", "m", "deduct(qty)", tag="5")
    s.ret("m", "h", "balanceAfter")
    s.frag_end()
    s.call("h", "o", "setStatus(ACCEPTED)", tag="6")
    s.ret("o", "h", "done")
    s.send("h", "q", "print(baristaTicket)", tag="6")
    s.create("h", "e", "«create» new(orderId, ACCEPTED)", tag="7")
    s.ret("h", "c", "accepted")
    return s


def ssd_close_shift():
    s = Sequence("SSD: Close Shift", [("c", "Cashier", "actor", 120), ("sys", ": System", "object", 620)], 900)
    s.activate("sys")
    s.call("c", "sys", "closeShift()", tag="1", activate=False)
    s.ret("sys", "c", "expected cash, materials to count", deactivate=False, tag="2")
    s.frag("opt", "[materials are marked for counting]", 40, 860)
    s.call("c", "sys", "enterMaterialCounts(counts)", tag="2a", activate=False)
    s.ret("sys", "c", "differences saved", deactivate=False)
    s.frag_end()
    s.call("c", "sys", "enterCountedCash(counted, kept)", tag="3", activate=False)
    s.ret("sys", "c", "variance", deactivate=False, tag="4")
    s.frag("opt", "[variance ≠ 0]", 40, 860)
    s.call("c", "sys", "confirmVariance()", tag="3a", activate=False)
    s.ret("sys", "c", "confirmed", deactivate=False)
    s.frag_end()
    s.ret("sys", "c", "shift closed, report printed", deactivate=False, tag="6")
    s.deactivate("sys")
    return s


def _cmsg(d, x, y, text, vec, anchor="start"):
    """A numbered message with a small arrow showing its direction."""
    import math
    L = math.hypot(*vec)
    ux, uy = vec[0] / L, vec[1] / L
    w = len(text) * 6.5
    ax = x - 16 if anchor == "start" else x - w - 16
    ay = y - 4
    d.front.append(f'<line x1="{ax - ux * 9:.1f}" y1="{ay - uy * 9:.1f}" x2="{ax + ux * 9:.1f}" y2="{ay + uy * 9:.1f}" '
                   f'stroke="#b7862b" stroke-width="2" marker-end="url(#m-filled)"/>')
    d.text(x, y - 4, text, size=12, anchor=anchor, halo=True, color="#2d3b5a")


def collab_sell():
    d = Diagram(1280, 560, "Collaboration diagram: Sell Counter Order")
    d.actor("c", 80, 280, "Cashier")
    d.obj("h", 440, 280, ": CheckoutHandler")
    d.obj("s", 440, 80, "s : Shift")
    d.obj("o", 800, 280, ": Order")
    d.obj("p", 1200, 280, "p : Product")
    d.obj("m", 800, 480, "m : RawMaterial")
    d.obj("pay", 130, 480, ": Payment")
    d.obj("q", 440, 480, ": PrintQueue")
    for a, b in [("c", "h"), ("h", "s"), ("h", "o"), ("o", "p"), ("h", "m"), ("h", "pay"), ("h", "q")]:
        d.connect(a, b, width=1.5)
    _cmsg(d, 150, 306, "1: checkout(items, type, payments)", (1, 0))
    _cmsg(d, 470, 160, "1.1: open = isOpen()", (0, -1))
    _cmsg(d, 470, 180, "1.7: addSale(order)", (0, -1))
    _cmsg(d, 560, 250, "1.2: «create» new(items, type)", (1, 0))
    _cmsg(d, 560, 268, "1.3: total = calculateTotal()", (1, 0))
    _cmsg(d, 880, 268, "1.3.1 *[each item]: getPrice(size, modifiers)", (1, 0))
    _cmsg(d, 640, 362, "1.5 *[each recipe line]: deduct(qty)", (360, 200))
    _cmsg(d, 470, 400, "1.8: print(receipt, ticket)", (0, 1))
    _cmsg(d, 300, 420, "1.6: «create» new(method, amount)", (-310, 200), anchor="end")
    x, y = 395, 260
    d.mid.append(f'<path d="M{x},{y} C{x - 10},{y - 70} {x - 70},{y - 50} {x - 40},{y}" fill="none" stroke="#1d2433" stroke-width="1.5"/>')
    _cmsg(d, 330, 205, "1.4: checkPayment(total, payments)", (0, 1), anchor="end")
    return d


def legend():
    s = Sequence("Sequence diagram symbols", [("a", ": Handler", "object", 160), ("b", "c : Course", "object", 520)], 900, gap=36)
    s.activate("a")
    s.call("a", "b", "call: checkSeats()   (solid line, filled arrowhead)")
    s.ret("b", "a", "return: seatsLeft   (dashed line, open arrowhead)")
    s.send("a", "b", "send: notify(r)   (solid line, open arrowhead, no waiting)")
    s.deactivate("a")
    return s


ALL = [
    ("ssd_sell", "sell", ssd_sell, "System sequence diagram (black box): only the Cashier and : System. The checks inside the system are hidden; "
     "the alt fragment carries the main flow and the alternative flows 5a and 6a."),
    ("sd_sell", "sell", sd_sell_objects, "The black box opened: the handler receives the cashier's request, the objects come from the domain classes. "
     "The Order and the Payment are created, so their lifelines start lower. Printing is a send: the sale does not wait for the printer."),
    ("collab_sell", "sell", collab_sell, "The same interaction as a collaboration diagram: objects and links, with nested numbers (1.1, 1.2 … are sent "
     "while message 1 is handled; * marks a repeated message)."),
    ("ssd_incoming", "incoming", ssd_incoming, "SSD with the secondary actor: the INBYTE Platform sends the order and receives the status (send messages)."),
    ("sd_incoming", "incoming", sd_incoming_objects, "Accept path with objects. The SyncEvent is created and waits in the sync queue, so a lost network never loses the status."),
    ("ssd_close", "close_shift", ssd_close_shift, "SSD of Close Shift: two opt fragments for the alternative flows 2a and 3a."),
]
