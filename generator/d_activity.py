"""Activity diagrams with swimlanes (Tutorial 4).

Lanes run down the page (Tutorial 4, slide 30: across or down are both correct).
Gold tags = the step of the use case description (main or alternative flow).
"""
from svg import Diagram


def G(d, a, b, guard, via=None, dx=0, dy=-9, seg=0, anchor="middle"):
    """A flow that leaves a decision with its guard."""
    return d.flow(a, b, via, guard=guard, label_seg=seg, label_dx=dx, label_dy=dy, label_anchor=anchor)


def sell_counter_order():
    d = Diagram(830, 1390, "Activity diagram: Sell Counter Order")
    d.vlanes(20, 20, 1350, [("Cashier", 330), ("System", 460)])
    C, CA, S, SA = 150, 285, 515, 705
    d.initial("i", C, 90)
    d.action("a1", C, 160, "Select products,\nsize and modifiers", w=150, step="1")
    d.action("a2", C, 250, "Select order type", w=150, step="2")
    d.decision("d1", C, 330)
    d.action("a2a", CA, 400, "Select table", w=110, step="2a")
    d.decision("m1", C, 470)
    d.action("a3", S, 470, "Calculate prices,\ndiscounts and total", w=160, step="3")
    d.decision("m2", C, 560)
    d.action("a4", C, 640, "Enter payment", w=150, step="4")
    d.action("a5", S, 640, "Check payment\ncovers the total", w=160, step="5")
    d.decision("d2", S, 720)
    d.action("a5a", SA, 720, "Ask for the\nmissing amount", w=130, step="5a")
    d.action("a6", S, 800, "Check stock of\nevery material", w=160, step="6")
    d.decision("d3", S, 880)
    d.action("a6a", SA, 880, "Show shortage;\nnothing is saved", w=140, step="6a")
    d.final("f1", SA, 960)
    d.action("a7", S, 970, "Deduct stock; save the\norder and payments", w=190, step="7")
    d.bar("fork", S, 1045, 300, vertical=False)
    d.action("a8a", S - 90, 1115, "Print customer\nreceipt", w=140, step="8")
    d.action("a8b", S + 90, 1115, "Print barista\nticket", w=140, step="8")
    d.bar("join", S, 1185, 300, vertical=False)
    d.action("a9", C, 1260, "Give receipt\nand change", w=150)
    d.final("f2", C, 1335)

    d.flow("i", "a1")
    d.flow("a1", "a2")
    d.flow("a2", "d1")
    G(d, "d1", "a2a", "[dine-in]", via=[(CA, 330)], dx=0, dy=-10)
    G(d, "d1", "m1", "[takeaway, pickup\nor delivery]", dx=-8, dy=0, anchor="end")
    d.flow("a2a", "m1", via=[(CA, 470)])
    d.flow("m1", "a3")
    d.flow("a3", "m2", via=[(S, 525), (C, 525)])
    d.flow("m2", "a4")
    d.flow("a4", "a5")
    d.flow("a5", "d2")
    G(d, "d2", "a5a", "[paid < total]", dx=0, dy=-10)
    d.flow("a5a", "m2", via=[(SA, 560)])
    G(d, "d2", "a6", "[paid ≥ total]", dx=10, dy=0, anchor="start")
    d.flow("a6", "d3")
    G(d, "d3", "a6a", "[stock short]", dy=-10)
    d.flow("a6a", "f1")
    G(d, "d3", "a7", "[enough stock]", dx=10, dy=-4, anchor="start")
    d.flow("a7", "fork")
    d.flow((S - 90, 1048.5), "a8a")
    d.flow((S + 90, 1048.5), "a8b")
    d.flow("a8a", (S - 90, 1181.5))
    d.flow("a8b", (S + 90, 1181.5))
    d.flow("join", "a9", via=[(S, 1260)])
    d.flow("a9", "f2")
    return d


def handle_incoming_order():
    d = Diagram(960, 990, "Activity diagram: Handle Incoming Order")
    d.vlanes(20, 20, 960, [("INBYTE Platform", 210), ("System", 420), ("Cashier", 290)])
    P, S, SA, C, CA = 125, 400, 570, 730, 870
    d.initial("i", P, 90)
    d.action("p1", P, 165, "Send new\nonline order", w=130, step="1")
    d.action("s1", S, 165, "Save as pending;\nalert the cashier", w=160, step="1")
    d.action("c1", C, 165, "Open order\nin the inbox", w=130, step="2")
    d.action("s2", S, 255, "Recalculate total\nwith café prices", w=160, step="3")
    d.decision("d1", C, 255)
    d.action("c2", C, 335, "Accept order", w=110, step="4")
    d.action("c3", CA, 335, "Enter rejection\nreason", w=110, step="4a")
    d.action("s3", S, 335, "Check stock", w=160, step="5")
    d.decision("d2", S, 415)
    d.action("s4", SA, 415, "Show shortage", w=120, step="5a")
    d.action("s5", S, 495, "Deduct stock\n(once per order)", w=160, step="5")
    d.bar("fork", S - 40, 565, 200, vertical=False)
    d.action("s6a", S - 105, 635, "Set status\nto accepted", w=115, step="6")
    d.action("s6b", S + 25, 635, "Print barista\nticket", w=115, step="6")
    d.bar("join", S - 40, 705, 200, vertical=False)
    d.action("s7", SA, 705, "Save as rejected\nwith the reason", w=120, step="4a")
    d.decision("m1", S - 40, 775)
    d.action("s8", S - 40, 855, "Send status to\nthe platform", w=150, step="7")
    d.action("p2", P, 855, "Receive order\nstatus", w=130)
    d.final("f", P, 935)

    d.flow("i", "p1")
    d.flow("p1", "s1")
    d.flow("s1", "c1")
    d.flow("c1", "s2", via=[(C, 210), (S, 210)])
    d.flow("s2", "d1")
    G(d, "d1", "c2", "[accept]", dx=8, dy=0, anchor="start")
    G(d, "d1", "c3", "[reject]", via=[(CA, 255)], dy=-10)
    d.flow("c2", "s3")
    d.flow("s3", "d2")
    G(d, "d2", "s4", "[short]", dy=-10)
    d.flow("s4", "c3", via=[(SA, 380), (CA, 380)])
    G(d, "d2", "s5", "[enough]", dx=8, dy=0, anchor="start")
    d.flow("s5", (S, 561.5))
    d.flow((S - 105, 568.5), "s6a")
    d.flow((S + 25, 568.5), "s6b")
    d.flow("s6a", (S - 105, 701.5))
    d.flow("s6b", (S + 25, 701.5))
    d.flow("join", "m1")
    d.flow("c3", "s7", via=[(CA, 705)])
    d.flow("s7", "m1", via=[(SA, 775)])
    d.flow("m1", "s8")
    d.flow("s8", "p2")
    d.flow("p2", "f")
    return d


def close_shift():
    d = Diagram(830, 1080, "Activity diagram: Close Shift")
    d.vlanes(20, 20, 1045, [("Cashier", 330), ("System", 460)])
    C, CA, S, SA = 150, 285, 515, 705
    d.initial("i", C, 90)
    d.action("c1", C, 160, "Select\n“Close shift”", w=150, step="1")
    d.action("s1", S, 160, "Calculate expected cash", w=190, step="2")
    d.decision("d1", S, 240)
    d.action("c2", CA, 320, "Count marked\nraw materials", w=120, step="2a")
    d.action("s2", S, 320, "Save counts; post a\nmovement per difference", w=190, step="2a")
    d.decision("m1", S, 400)
    d.action("c3", C, 400, "Count the cash; enter\ncounted and kept cash", w=170, step="3")
    d.action("s3", S, 480, "Calculate variance\n(counted − expected)", w=190, step="4")
    d.decision("d2", S, 560)
    d.action("c4", C, 560, "Confirm the\nvariance", w=150, step="3a")
    d.decision("m2", S, 650)
    d.action("s4", S, 730, "Close the shift;\nsave its totals", w=190, step="5")
    d.action("s5", S, 820, "Print shift report\n(«include» Print Receipt)", w=200, step="6")
    d.action("c5", C, 910, "Hand over the cash", w=150)
    d.final("f", C, 990)

    d.flow("i", "c1")
    d.flow("c1", "s1")
    d.flow("s1", "d1")
    G(d, "d1", "c2", "[materials marked\nfor counting]", via=[(CA, 240)], dy=-14)
    G(d, "d1", "m1", "[none marked]", via=[(SA + 40, 240), (SA + 40, 400)], dy=-10)
    d.flow("c2", "s2")
    d.flow("s2", "m1")
    d.flow("m1", "c3")
    d.flow("c3", "s3", via=[(C, 480)])
    d.flow("s3", "d2")
    G(d, "d2", "c4", "[variance ≠ 0]", dy=-10)
    G(d, "d2", "m2", "[variance = 0]", dx=8, dy=0, anchor="start")
    d.flow("c4", "m2", via=[(C, 650)])
    d.flow("m2", "s4")
    d.flow("s4", "s5")
    d.flow("s5", "c5", via=[(S, 870), (C, 870)])
    d.flow("c5", "f")
    return d


def return_items():
    d = Diagram(830, 1140, "Activity diagram: Return Order Items")
    d.vlanes(20, 20, 1105, [("Cashier", 330), ("System", 460)])
    C, CA, S, SA = 150, 285, 515, 705
    d.initial("i", C, 90)
    d.action("c1", C, 160, "Find the order\nby its number", w=150, step="1")
    d.action("s1", S, 160, "Show items with sold and\nreturned quantities", w=200, step="2")
    d.decision("m0", C, 250)
    d.action("c2", C, 330, "Select items, quantities,\nreason and refund method", w=190, step="3")
    d.action("s2", S, 330, "Check each quantity", w=190, step="4")
    d.decision("d1", S, 410)
    d.action("s2a", SA, 410, "Reject: more than\nthe sold quantity", w=150, step="4a")
    d.action("s3", S, 490, "Calculate refund from\nthe net line prices", w=190, step="5")
    d.action("s4", S, 570, "Save return;\nrestore the stock", w=190, step="6")
    d.decision("d2", S, 650)
    d.action("s5a", S - 130, 740, "Record cash return\nin the drawer", w=150, step="6a")
    d.action("s5b", S + 110, 740, "Add to the\ncustomer balance", w=140, step="6b")
    d.decision("m1", S, 830)
    d.action("s6", S, 910, "Print return receipt", w=190, step="7")
    d.action("c3", C, 990, "Give the refund\nto the customer", w=150)
    d.final("f", C, 1070)

    d.flow("i", "c1")
    d.flow("c1", "s1")
    d.flow("s1", "m0", via=[(S, 208), (C, 208)])
    d.flow("m0", "c2")
    d.flow("c2", "s2")
    d.flow("s2", "d1")
    G(d, "d1", "s2a", "[too many]", dy=-10)
    d.flow("s2a", "m0", via=[(795, 410), (795, 250)])
    G(d, "d1", "s3", "[allowed]", dx=8, dy=0, anchor="start")
    d.flow("s3", "s4")
    d.flow("s4", "d2")
    G(d, "d2", "s5a", "[cash]", via=[(S - 130, 650)], dy=-10)
    G(d, "d2", "s5b", "[customer balance]", via=[(S + 110, 650)], dy=-10, dx=10)
    G(d, "d2", "m1", "[card, wallet,\nInstaPay, transfer]", dx=-8, dy=62, anchor="end")
    d.flow("s5a", "m1", via=[(S - 130, 830)])
    d.flow("s5b", "m1", via=[(S + 110, 830)])
    d.flow("m1", "s6")
    d.flow("s6", "c3", via=[(S, 990)])
    d.flow("c3", "f")
    return d


ALL = [
    ("sell", sell_counter_order,
     "Two lanes (Cashier, System). Alternative flows 2a, 5a and 6a become decisions with guards; 5a loops back through a merge. "
     "After the order is saved, the two prints run in parallel (fork and join)."),
    ("incoming", handle_incoming_order,
     "Three lanes: the INBYTE Platform is an outside system, so it gets its own lane. Accept and reject paths meet again in a merge "
     "before the status is sent back. Verify Transfer Payment («extend») is described on its own."),
    ("close_shift", close_shift,
     "Count Shift Materials («extend») appears as the guarded path 2a. A variance that is not zero needs the cashier's confirmation (3a)."),
    ("return", return_items,
     "The refund method decides the extra step (6a, 6b). Every decision has guards that cover each case once."),
]


def legend():
    d = Diagram(1180, 130, "Activity diagram symbols")
    items = [("Initial node", "initial"), ("Action", "action"), ("Control flow", "flow"), ("Decision / merge", "decision"),
             ("Guard", "guard"), ("Activity final", "final"), ("Flow final", "flow_final"), ("Fork / join", "bar")]
    x = 70
    for name, kind in items:
        if kind == "initial":
            d.initial(None, x, 50)
        elif kind == "action":
            d.action(None, x, 50, "Check stock", w=110, h=40)
        elif kind == "flow":
            d.line([(x - 45, 50), (x + 45, 50)], end="filled")
        elif kind == "decision":
            d.decision(None, x, 50)
        elif kind == "guard":
            d.line([(x - 45, 50), (x + 45, 50)], end="filled")
            d.text(x, 38, "[enough]", size=12, color="#7a4f06")
        elif kind == "final":
            d.final(None, x, 50)
        elif kind == "flow_final":
            d.flow_final(None, x, 50)
        elif kind == "bar":
            d.bar(None, x, 50, 90, vertical=False)
        d.text(x, 105, name, size=12.5, weight="bold")
        x += 148
    return d
