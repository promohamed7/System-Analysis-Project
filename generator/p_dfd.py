"""Page 6: data flow diagrams (Tutorial 5)."""
from svg import esc
from page import layout, section, figure
from pages_models import ul, table
import d_dfd


def build(write):
    body = section("1", "The structured approach",
                   "Processes and data kept apart, and both visible (Tutorial 5). What we already have helps us draw the DFD:",
                   table(["We already have", "It becomes in a DFD", "INBYTE Café"], [
                       ["Actors and stakeholders (Part 1–2)", "External entities", "Customer, Cashier, Owner, Supplier, INBYTE Platform"],
                       ["Use cases (Part 2)", "Processes", "Sell Order, Handle Online Order, Process Return, Manage Shift …"],
                       ["Domain classes (Part 4)", "Data stores", "D1 Menu, D2 Raw Materials, D3 Orders, D4 Shifts and Drawer, D5 Suppliers, D6 Customers"],
                   ]) +
                   '<div class="callout">In the DFD the <b>Customer</b> and the <b>Supplier</b> appear as external entities: they are the first '
                   "source of the order, payment and invoice data, even if the cashier or owner types it. The Thermal Printer is a device "
                   "inside the café's setup; the receipt it prints is shown as a flow to the Customer.</div>")
    sym = table(["Symbol (Gane &amp; Sarson)", "Name", "Rule for the name"], [
        ["Shaded rectangle", "External entity", "A noun: Customer, Supplier. A slash in the corner marks an entity drawn twice."],
        ["Rounded rectangle with a number band", "Process", "Verb + noun: Sell Order. Numbered 0, 1, 2 … or 1.1, 1.2 …"],
        ["Open-ended rectangle with D-number", "Data store", "A noun: D3 Orders"],
        ["Arrow", "Data flow", "A noun: Payment, New order. Double-headed when a process reads and updates the same store."],
    ])
    body += section("2", "Symbols and rules", "Data reaches a store only through a process; no entity → store, store → store or entity → entity flows; "
                    "every process has at least one input and one output.", sym)
    for key, fn, cap in d_dfd.ALL:
        title = {"context": "Context diagram", "d0": "Diagram 0", "child1": "Child diagram of process 1"}[key]
        num = {"context": "3", "d0": "4", "child1": "5"}[key]
        body += section(num, title, None, figure(fn().render(min_width=820), f"<b>{title}.</b> {esc(cap)}"))
    rows = [[esc(lab), esc(e), "in" if dr == "in" else "out", "✓", f"✓ process {d_dfd.D0_PROCESS[lab]}"]
            for e, lab, dr in d_dfd.CONTEXT_FLOWS]
    body += section("6", "Balancing",
                    "A lower level must have exactly the same inputs and outputs as the level above it.",
                    "<h3>Context diagram ↔ Diagram 0</h3>" +
                    table(["Data flow", "Entity", "Direction", "Context", "Diagram 0"], rows) +
                    "<h3>Diagram 0 process 1 ↔ child diagram</h3>" +
                    table(["Data flow", "From / to", "Diagram 0 · process 1", "Child diagram"], [
                        ["Order details", "from Customer", "✓", "✓ into 1.1"],
                        ["Payment", "from Customer", "✓", "✓ into 1.3"],
                        ["Receipt", "to Customer", "✓", "✓ from 1.6"],
                        ["Product prices", "from D1 Menu", "✓", "✓ into 1.1 and 1.2"],
                        ["Material stock", "D2, read and update", "✓", "✓ 1.4"],
                        ["New order", "to D3 Orders", "✓", "✓ from 1.5"],
                        ["Cash sale", "to D4 Shifts and Drawer", "✓", "✓ from 1.3"],
                        ["Customer stamps", "D6, read and update", "✓", "✓ 1.5"],
                    ]) +
                    "<p>New flows such as <i>Order lines</i>, <i>Priced order</i> and <i>Paid order</i> stay inside process 1, so the outside view does not change.</p>")
    checks = ul(["One process (0) and no data stores on the context diagram.",
                 "8 processes on Diagram 0 (7 to 9 is the guideline), each named verb + noun and numbered.",
                 "Child processes keep the parent's number: 1.1 … 1.6.",
                 "No black holes (only inputs) and no miracles (only outputs).",
                 "No decisions are drawn: “stock short” or “paid less than the total” belong in the process description.",
                 "Double-headed arrows only where a process reads and updates the same store."], "checklist")
    body += section("7", "Checklist (Tutorial 5)", None, checks)
    write("06-data-flow-diagrams.html", layout("06-data-flow-diagrams.html", "Part 6 · Tutorial 5",
                                               "Data Flow Diagrams",
                                               "The structured view of INBYTE Café: where the data comes from, what the system does with it, and where it is kept.", body))
