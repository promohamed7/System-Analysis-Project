"""Domain model class diagrams (Tutorial 3), in three parts."""
from svg import Diagram


def part_sales():
    d = Diagram(1320, 930, "Domain model part 1: sales, orders and customers")
    d.classbox("user", 40, 40, "User", ["username", "pinHash", "role", "isActive"], ["login()"])
    d.classbox("shift", 300, 30, "Shift", ["openedAt", "closedAt", "openingCash", "expectedCash", "countedCash", "variance"], ["close()"])
    d.classbox("table", 620, 40, "Table", ["number", "label", "qrToken", "status"], ["reset()"])
    d.classbox("person", 900, 30, "Person", ["name", "phone"])
    d.classbox("customer", 900, 175, "Customer", ["stamps", "note"], ["earnStamps()", "redeemReward()"])
    d.classbox("balance", 1140, 175, "BalanceEntry", ["type", "amount", "createdAt"])
    d.classbox("payment", 40, 300, "Payment", ["method", "amount", "reference", "status"], ["verify()"])
    d.classbox("order", 330, 300, "Order", ["orderNo", "type", "channel", "status", "paymentStatus", "total", "createdAt"],
               ["calculateTotal()", "accept()", "reject(reason)"], w=165)
    d.classbox("promo", 1140, 360, "Promotion", ["name", "type", "value", "couponCode", "startDate", "endDate"], ["isActive()"])
    d.classbox("online", 40, 560, "OnlineOrder", ["platformOrderId", "customerName", "customerPhone", "deliveryAddress"])
    d.classbox("item", 600, 600, "OrderItem", ["quantity", "unitPrice", "discount", "note"])
    d.classbox("product", 900, 600, "Product", ["name", "price", "barcode", "isActive"])
    d.classbox("option", 1140, 610, "ModifierOption", ["name", "priceDelta"])
    d.classbox("ret", 290, 660, "Return", ["returnDate", "reason", "refundMethod", "refundAmount"])
    d.classbox("retitem", 590, 800, "ReturnItem", ["quantity", "refund"])

    d.relate("user", "shift", "opens", "1", "0..*", via=None)
    d.relate(d.side("shift", "s", 0), d.side("order", "n", -7), "records", "1", "0..*", name_dx=30, name_dy=0)
    d.relate(d.side("table", "s", -30), d.side("order", "n", 60), "seats", "0..1", "0..*", name_dx=10, name_dy=-6, flip_a=True, flip_b=True)
    d.relate(d.side("customer", "s", 0), d.side("order", "e", -30), "places", "0..1", "0..*",
             via=[(d.side("customer", "s")[0], 340)], name_dy=-9, flip_a=True)
    d.relate("customer", "balance", "has", "1", "0..*")
    d.relate("customer", "person", kind="inherit")
    d.relate(d.side("promo", "w", 40), d.side("order", "e", 80), "applied to", "0..*", "0..*", flip_a=True)
    d.relate("order", "payment", "paid by", "1", "0..*", flip_b=True)
    d.relate(d.side("online", "n", 0), d.side("order", "w", 80), kind="inherit",
             via=[(d.side("online", "n")[0], d.side("order", "w", 80)[1])])
    d.relate(d.side("order", "s", 40), d.side("item", "w", 0), "contains", "1", "1..*", kind="composition",
             via=[(d.side("order", "s", 40)[0], d.side("item", "w")[1])], name_seg=1, flip_b=True)
    d.relate("item", "product", "is for", "0..*", "1")
    d.relate("product", "option", "offers", "0..*", "0..*")
    d.relate(d.side("item", "s", 30), d.side("option", "s", 0), "with", "0..*", "0..*",
             via=[(d.side("item", "s", 30)[0], 760), (d.side("option", "s")[0], 760)], name_seg=1, name_dy=12, flip_b=True)
    d.relate(d.side("ret", "n", 0), d.side("order", "s", -30), "refunds", "0..*", "1",
             via=[(d.side("ret", "n")[0], 600), (d.side("order", "s", -30)[0], 600)], name_seg=1, name_dy=-9)
    d.relate(d.side("ret", "s", 0), d.side("retitem", "w", 0), "contains", "1", "1..*", kind="composition",
             via=[(d.side("ret", "s")[0], d.side("retitem", "w")[1])], name_seg=1, flip_b=True)
    rx = d.side("retitem", "n")[0]
    d.relate((rx, d.side("retitem", "n")[1]), (rx, d.side("item", "s")[1]), "returns", "0..*", "1",
             name_dx=-30, name_dy=8)
    return d


def part_inventory():
    d = Diagram(1300, 820, "Domain model part 2: menu, recipes, inventory and purchasing")
    d.classbox("category", 40, 40, "Category", ["name", "sortOrder"])
    d.classbox("product", 40, 230, "Product", ["name", "price", "barcode", "isActive"], ["cost()"])
    d.classbox("group", 40, 470, "ModifierGroup", ["name", "isRequired", "maxChoices"])
    d.classbox("option", 40, 660, "ModifierOption", ["name", "priceDelta"])
    d.classbox("material", 470, 230, "RawMaterial", ["name", "category", "unit", "currentStock", "averageCost", "lowStockLimit"],
               ["isLow()", "addStock(qty, cost)", "deduct(qty)"], w=170)
    d.classbox("recipe", 260, 40, "RecipeLine", ["quantity", "size"])
    d.classbox("movement", 250, 600, "StockMovement", ["type", "quantityDelta", "balanceAfter", "unitCost", "reason", "createdAt"], w=170)
    d.classbox("supplier", 1060, 40, "Supplier", ["name", "phone", "balance"], ["pay(amount)"])
    d.classbox("invoice", 820, 230, "PurchaseInvoice", ["invoiceNo", "date", "total", "paidAmount"], ["post()"])
    d.classbox("invline", 820, 410, "InvoiceLine", ["quantity", "unitCost"])
    d.classbox("spay", 1080, 230, "SupplierPayment", ["amount", "method", "date"])
    d.classbox("stocktake", 470, 620, "Stocktake", ["startedAt", "status", "committedAt"], ["finalize()"])
    d.classbox("stline", 760, 620, "StocktakeLine", ["expectedQty", "countedQty", "variance"])

    d.relate("category", "product", "groups", "1", "0..*", name_dx=-30, name_dy=0)
    d.relate("product", "group", "uses", "0..*", "0..*", name_dx=-24, name_dy=0)
    d.relate("group", "option", "has", "1", "1..*", kind="composition", name_dx=-24, name_dy=0)
    # Product -- RawMaterial with association class RecipeLine
    pa = d.side("product", "e", -20)
    d.relate(pa, (d.side("material", "w")[0], pa[1]), "made from", "0..*", "0..*", name_dx=70, name_dy=16)
    rx, ry = d.side("recipe", "s")
    d.relate((rx, ry), (rx, pa[1]), kind="dashed")
    d.relate(d.side("material", "s", -50), d.side("movement", "n", 40), "changed by", "1", "0..*", name_dx=-40, name_dy=0)
    d.relate("supplier", "invoice", "issues", "1", "0..*",
             via=[(d.side("invoice", "n")[0], d.side("supplier", "w")[1])], name_seg=0)
    d.relate("supplier", "spay", "receives", "1", "0..*", name_dx=44, name_dy=0)
    d.relate("invoice", "invline", "contains", "1", "1..*", kind="composition", name_dx=-40, name_dy=0)
    iw = d.side("invline", "w")
    me = d.side("material", "e", 60)
    d.relate(iw, me, "buys", "0..*", "1", via=[(730, iw[1]), (730, me[1])], name_seg=0, name_dy=-9)
    d.relate("stocktake", "stline", "contains", "1", "1..*", kind="composition")
    d.relate(d.side("stline", "n", -20), d.side("material", "s", 50), "counts", "0..*", "1", name_dx=24, name_dy=-4)
    return d


def part_staff():
    d = Diagram(1180, 600, "Domain model part 3: staff, shifts and money")
    d.classbox("person", 40, 30, "Person", ["name", "phone"])
    d.classbox("employee", 40, 200, "Employee", ["jobTitle", "monthlySalary", "startDate"])
    d.classbox("customer", 260, 40, "Customer", ["stamps", "note"])
    d.classbox("attendance", 40, 420, "Attendance", ["clockIn", "clockOut"], ["hours()"])
    d.classbox("salary", 280, 420, "SalaryPayment", ["period", "amount", "bonus", "deduction"], ["net()"])
    d.classbox("user", 500, 200, "User", ["username", "pinHash", "role", "isActive"], ["login()"])
    d.classbox("role", 500, 30, "RolePermission", ["role", "screen", "allowed"])
    d.classbox("shift", 760, 180, "Shift", ["openedAt", "closedAt", "openingCash", "expectedCash", "countedCash", "variance"], ["close()"])
    d.classbox("drawer", 760, 420, "DrawerMovement", ["type", "amount", "reason", "createdAt"])
    d.classbox("expense", 1000, 420, "Expense", ["category", "amount", "date", "note"])

    d.relate("employee", "person", kind="inherit")
    d.relate(d.side("customer", "w", 0), d.side("person", "e", 0), kind="inherit",
             via=None)
    d.relate("employee", "attendance", "records", "1", "0..*", name_dx=-36, name_dy=0)
    d.relate(d.side("employee", "s", 40), d.side("salary", "n", 0), "receives", "1", "0..*",
             via=[(d.side("employee", "s", 40)[0], 380), (d.side("salary", "n")[0], 380)], name_seg=1, name_dy=-8)
    d.relate("employee", "user", "logs in as", "0..1", "0..1", name_dy=-9)
    d.relate("role", "user", "controls", "0..*", "0..*", name_dx=-40, name_dy=0, flip_a=True)
    d.relate("user", "shift", "opens", "1", "0..*")
    d.relate("shift", "drawer", "holds", "1", "0..*", kind="composition", name_dx=-30, name_dy=0)
    d.relate("expense", "drawer", "paid by", "0..*", "0..1")
    return d


ALL = [
    ("1", part_sales, "Sales, orders and customers. Order is the central event. OnlineOrder is a special kind of Order "
     "(inheritance). An Order owns its items (composition), and so does a Return."),
    ("2", part_inventory, "Menu, recipes, inventory and purchasing. RecipeLine is an association class: the quantity belongs "
     "to the link between one Product and one RawMaterial, like Registration between Student and Course."),
    ("3", part_staff, "Staff, shifts and money. Employee and Customer are kinds of Person. A User (login) may belong to an Employee; "
     "a Shift owns its drawer movements."),
]
