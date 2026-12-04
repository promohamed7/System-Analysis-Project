"""Page 4: domain classes and the domain model class diagram (Tutorial 3)."""
from svg import esc
from page import layout, section, figure
from pages_models import ul, table
import data as D
import d_class


def n(s):
    return f'<u>{esc(s)}</u>'


def v(s):
    return f'<b><i>{esc(s)}</i></b>'


def build(write):
    sell = D.uc("sell")
    body = section("1", "From use cases to classes",
                   "Use case = what the user wants to do. Domain class = what the system must remember (Tutorial 3, slide 7).",
                   "<p>A domain class is a type of thing in the café's business that the system must remember information about. "
                   "We find the classes with the two techniques of Tutorial 3, then filter the candidates, then draw the class diagram in six steps: "
                   "<b>collect → find candidates → filter → draw the classes → connect → refine</b>.</p>")

    brain = table(["Kind of thing (checklist)", "Found in INBYTE Café", "Keep?"], [
        ["Roles played by people", "Cashier, Owner (logins), Employee, Customer, Supplier", "✓ User, Employee, Customer, Supplier"],
        ["Tangible things", "Product, raw material (milk, beans, cups), table, receipt", "✓ Product, RawMaterial, Table · ✗ receipt (printed output)"],
        ["Organizational units", "Menu category, modifier group", "✓ Category, ModifierGroup"],
        ["Events and interactions", "Sale (order), payment, return, shift, drawer movement, purchase, supplier payment, stock movement, stocktake, attendance, salary payment, expense",
         "✓ all of them: each has a date and data the café tracks"],
        ["Sites and locations", "Café table", "✓ Table (already found)"],
        ["Devices", "Thermal printer, cash drawer", "✗ printer is an actor; the drawer is described by Shift"],
    ])
    body += section("2", "Technique 1: brainstorm the kinds of things",
                    "Ask “what things do you work with?” and keep a thing only if the system must remember information about it.", brain)

    parse = (f"<div class='card'><h4>{sell['id']} · {esc(sell['name'])} · main flow</h4><ol>"
             f"<li>{n('Cashier')} {v('selects')} {n('products')}, with their {n('size')} and {n('modifiers')}, and the {n('quantity')}.</li>"
             f"<li>{n('Cashier')} {v('selects')} the {n('order type')} (takeaway, dine-in {n('table')}, pickup or delivery).</li>"
             f"<li>{n('System')} {v('calculates')} the {n('prices')}, {n('discounts')} and the {n('total')}.</li>"
             f"<li>{n('Cashier')} {v('enters')} the {n('payment')}: one or more {n('methods')} and {n('amounts')}.</li>"
             f"<li>{n('System')} {v('checks')} that the payment covers the total and {v('calculates')} the {n('change')}.</li>"
             f"<li>{n('System')} {v('checks')} the {n('stock')} and {v('deducts')} it.</li>"
             f"<li>{n('System')} {v('saves')} the {n('order')} and its payments in the {n('shift')}.</li>"
             f"<li>{n('System')} {v('prints')} the {n('receipt')} and the {n('barista ticket')}.</li></ol>"
             "<p><u>underlined</u> = noun → candidate class or attribute · <b><i>bold italic</i></b> = verb → candidate operation. "
             "Postcondition: “the customer gets loyalty <u>stamps</u>”.</p></div>")
    lists = ("<div class='grid two'><div class='card'><h4>Nouns</h4><p>cashier, product, size, modifier, quantity, order type, table, system, price, "
             "discount, total, payment, method, amount, change, stock, order, shift, receipt, barista ticket, customer, stamps</p></div>"
             "<div class='card'><h4>Verbs</h4><p>select, calculate, enter, check, deduct, save, print</p>"
             "<p>→ operations such as <code>Order.calculateTotal()</code>, <code>RawMaterial.deduct()</code>, <code>Payment.verify()</code></p></div></div>")
    body += section("3", "Technique 2: the grammatical parse",
                    f"We take the description of {sell['id']} and mark the nouns and verbs (Tutorial 3, slides 12–13).", parse + lists)

    filt = table(["Candidate", "Decision", "Why (guiding question)"], [
        ["order", "✓ Class (event)", "Has its own number, date, status and total."],
        ["product", "✓ Class", "We store its name, price and barcode."],
        ["modifier", "✓ Class: ModifierOption", "Has a name and a price difference; belongs to a ModifierGroup."],
        ["payment", "✓ Class (event)", "An order may have several payments, each with a method, amount and status."],
        ["shift", "✓ Class (event)", "Has opening cash, expected cash, counted cash and variance."],
        ["table", "✓ Class", "Has a number, a QR token and a status."],
        ["cashier", "✓ Class: User", "We store the username, PIN and role. (The actor Cashier is the role; User is the record.)"],
        ["customer", "✓ Class", "We store the phone, the name and the stamps."],
        ["stock", "Class: RawMaterial + attribute currentStock", "Stock is a value of each raw material; each change is a StockMovement."],
        ["size, quantity, price, discount, total, amount, method", "Attributes", "Values that describe OrderItem, Order or Payment."],
        ["order type", "Attribute of Order", "COUNTER, DINE_IN, PICKUP, DELIVERY: a value, not a thing."],
        ["change", "Not a class (derived)", "Paid amount minus total; calculated, not stored."],
        ["stamps", "Attribute of Customer", "A count that describes the customer."],
        ["receipt, barista ticket", "✗ Remove (solution)", "Printed outputs of the system, not business things."],
        ["system", "✗ Remove (solution)", "The software itself."],
    ])
    body += section("4", "Filtering the candidates",
                    "Remove the solution, turn values into attributes, merge synonyms, drop what is only derived (Tutorial 3, slide 14).", filt)

    classes = table(["Class", "Kind", "Main attributes"], [
        ["User", "Role", "username, pinHash, role, isActive"],
        ["Person / Customer / Employee", "Role (inheritance)", "name, phone · stamps · jobTitle, monthlySalary"],
        ["Supplier", "Role", "name, phone, balance"],
        ["Product, Category", "Thing / unit", "name, price, barcode · name, sortOrder"],
        ["ModifierGroup, ModifierOption", "Thing", "name, isRequired · name, priceDelta"],
        ["RawMaterial", "Thing", "name, unit, currentStock, averageCost, lowStockLimit"],
        ["Table", "Site", "number, label, qrToken, status"],
        ["Order, OnlineOrder, OrderItem", "Event", "orderNo, type, channel, status, total · platformOrderId · quantity, unitPrice"],
        ["Payment, Return, ReturnItem", "Event", "method, amount, status · reason, refundMethod · quantity"],
        ["Shift, DrawerMovement", "Event", "openingCash, expectedCash, countedCash, variance · type, amount"],
        ["StockMovement, Stocktake, StocktakeLine", "Event", "type, quantityDelta, balanceAfter · status · countedQty, variance"],
        ["PurchaseInvoice, InvoiceLine, SupplierPayment", "Event", "invoiceNo, total · quantity, unitCost · amount"],
        ["Promotion, BalanceEntry", "Event / rule", "type, value, dates · type, amount"],
        ["Attendance, SalaryPayment, Expense, RolePermission", "Event / rule", "clockIn, clockOut · period, amount · category, amount · screen, allowed"],
        ["RecipeLine", "Association class", "quantity, size (of one Product–RawMaterial link)"],
    ])
    body += section("5", "The domain classes", "The result of the filter: the things INBYTE Café must remember.", classes)

    figs = ""
    for num, fn, cap in d_class.ALL:
        figs += figure(fn().render(), f"<b>Domain model, part {num}.</b> {esc(cap)}")
    key = ('<div class="key"><span>── association + name + multiplicity</span><span>◆── composition (part lives with the whole)</span>'
           '<span>──▷ inheritance (“is a”)</span><span>- - - association class</span>'
           '<span>Operations are optional in a domain model; only key ones are shown.</span></div>')
    body += section("6", "Domain model class diagram",
                    "Same UML notation as design, but only business concepts: no visibility, no data types, no IDs pointing to other classes "
                    "(those are associations). The model is drawn in three parts; a class that appears in two parts is the same class.",
                    figs + key)

    reading = table(["Association", "Left → right", "Right → left"], [
        ["Shift 1 — 0..* Order (records)", "One shift records zero or more orders.", "Each order is recorded in exactly one shift."],
        ["Order 1 ◆— 1..* OrderItem (contains)", "One order contains one or more items.", "Each item belongs to exactly one order."],
        ["OrderItem 0..* — 1 Product (is for)", "Each item is for exactly one product.", "One product appears in zero or more items."],
        ["Table 0..1 — 0..* Order (seats)", "One table seats zero or more orders (many at the same time).", "An order has zero (takeaway) or one table."],
        ["Product 0..* — 0..* RawMaterial (made from) + RecipeLine",
         "A product is made from zero or more raw materials.", "A raw material is used in zero or more products; the quantity is in RecipeLine."],
        ["Supplier 1 — 0..* PurchaseInvoice (issues)", "One supplier issues zero or more invoices.", "Each invoice is from exactly one supplier."],
    ])
    body += section("7", "Reading the multiplicity in both directions",
                    "The number next to a class counts objects of that class (Tutorial 3, slide 26).", reading)

    checks = ul(["No verbs as classes: Sell, Deduct and Print are operations or use cases, not classes.",
                 "No solution classes: no SalesScreen, Database or Printer class.",
                 "No links hidden in attributes: Order has no productId or customerId; they are associations.",
                 "Every association has a name and a multiplicity at both ends.",
                 "Events are classes: Order, Payment, Shift, StockMovement, PurchaseInvoice …",
                 "Order ◆ OrderItem and PurchaseInvoice ◆ InvoiceLine are compositions: delete the whole, the parts go too.",
                 "OrderItem is a normal class, not an association class, because the same product can appear twice in one order (with different modifiers)."],
                "checklist")
    body += section("8", "Checklist (common mistakes, Tutorial 3)", None, checks)
    write("04-class-diagram.html", layout("04-class-diagram.html", "Part 4 · Tutorial 3",
                                          "Domain Classes and the Class Diagram",
                                          "What things does INBYTE Café keep track of, and how are they linked?", body))
