"""Use case diagrams (Tutorial 2): one diagram per group of use cases."""
from svg import Diagram
from data import uc, SYSTEM_NAME


def U(d, key, x, y, w=176, h=58):
    u = uc(key)
    d.usecase(key, x, y, u["name"], uid=u["id"], w=w, h=h)


def W(d, key):
    """West point of a use case: association lines that end here never cut other ovals."""
    return d.side(key, "w")


def gen(d, x, child_y, parent_y):
    """Generalization arrow between two stacked actors (child below parent)."""
    d.line([(x, child_y - 40), (x, parent_y + 60)], end="tri", width=1.5)


def diagram_a():
    d = Diagram(1040, 640, "Use case diagram A: access and shifts")
    d.frame(210, 20, 620, 600, SYSTEM_NAME, "A · Access and shifts")
    d.actor("cashier", 110, 230, "Cashier")
    d.actor("owner", 110, 500, "Owner")
    d.system_actor("printer", 935, 470, "Thermal Printer")
    U(d, "login", 380, 100)
    U(d, "clock", 380, 185)
    U(d, "open_shift", 380, 270)
    U(d, "drawer", 380, 355, w=190)
    U(d, "close_shift", 380, 450)
    U(d, "activate", 380, 555)
    U(d, "count_materials", 660, 330, w=186)
    U(d, "print", 660, 470)
    for k in ["login", "clock", "open_shift", "drawer", "close_shift"]:
        d.assoc("cashier", k)
    d.assoc("owner", "activate")
    gen(d, 110, 500, 230)
    d.extend("count_materials", "close_shift", label_dx=22, label_dy=-6)
    d.include("close_shift", "print", label_dy=-10)
    d.assoc("printer", "print")
    return d


def diagram_b():
    d = Diagram(1120, 800, "Use case diagram B: sales and orders")
    d.frame(200, 20, 700, 765, SYSTEM_NAME, "B · Sales and orders")
    d.actor("cashier", 100, 520, "Cashier")
    d.actor("owner", 100, 715, "Owner")
    d.system_actor("platform", 1010, 300, "INBYTE Platform")
    d.system_actor("printer", 1010, 565, "Thermal Printer")
    U(d, "promo", 330, 105)
    U(d, "hold", 580, 100)
    U(d, "sell", 360, 200)
    U(d, "deduct", 720, 250)
    U(d, "incoming", 360, 375, w=190)
    U(d, "verify", 590, 445, w=190)
    U(d, "prep", 360, 480, w=200)
    U(d, "return", 360, 565)
    U(d, "print", 740, 565)
    U(d, "customer", 360, 650)
    U(d, "topup", 360, 730, w=200)
    for k in ["sell", "incoming", "prep", "return", "customer", "topup"]:
        d.assoc("cashier", W(d, k))
    gen(d, 100, 715, 520)
    d.extend("promo", "sell", label_dx=-34)
    d.extend("hold", "sell", label_dx=26, label_dy=-2)
    d.include("sell", "deduct", label_dy=-10)
    d.include("incoming", "deduct", label_dy=12)
    d.include("sell", "print", via=[(870, 200), (870, 520)], label_seg=1, label_dx=-38, label_dy=0)
    d.include("return", "print", label_dy=-10)
    d.extend("verify", "incoming", label_dx=20, label_dy=14)
    d.assoc("platform", "incoming")
    d.assoc("printer", "print")
    return d


def diagram_c():
    d = Diagram(760, 700, "Use case diagram C: menu, inventory and purchasing")
    d.frame(230, 20, 330, 665, SYSTEM_NAME, "C · Menu, inventory and purchasing")
    d.actor("owner", 105, 360, "Owner")
    keys = ["add_product", "update_product", "recipe", "create_promo", "add_material",
            "purchase", "pay_supplier", "waste", "stocktake"]
    y = 100
    for k in keys:
        U(d, k, 400, y, w=200)
        d.assoc("owner", W(d, k))
        y += 70
    d.text(660, 205, f"Menu\n({uc('add_product')['id']} to {uc('create_promo')['id']})", size=12, color="#5b6475")
    d.text(660, 530, f"Inventory and\npurchasing\n({uc('add_material')['id']} to {uc('stocktake')['id']})", size=12, color="#5b6475")
    d.mid.append('<path d="M580,100 Q600,100 600,120 L600,290 Q600,310 580,310" fill="none" stroke="#b7862b" stroke-width="1.5"/>')
    d.mid.append('<path d="M580,380 Q600,380 600,400 L600,660 Q600,680 580,680" fill="none" stroke="#b7862b" stroke-width="1.5"/>')
    return d


def diagram_d():
    d = Diagram(1060, 600, "Use case diagram D: administration and integration")
    d.frame(210, 20, 640, 565, SYSTEM_NAME, "D · Administration and integration")
    d.actor("owner", 105, 300, "Owner")
    d.system_actor("printer", 955, 105, "Thermal Printer")
    d.system_actor("platform", 955, 420, "INBYTE Platform")
    keys = ["add_table", "add_user", "salary", "expense", "reports", "backup"]
    y = 105
    for k in keys:
        U(d, k, 380, y)
        d.assoc("owner", k)
        y += 82
    U(d, "print", 680, 105)
    U(d, "sync", 680, 420, w=196)
    d.include("add_table", "print")
    d.assoc("printer", "print")
    d.assoc("platform", "sync")
    d.text(680, 478, "started by the system timer", size=11, color="#5b6475", italic=True)
    return d


ALL = [
    ("A", diagram_a, "Access and shifts. Owner inherits every use case of Cashier (generalization). "
     "Count Shift Materials runs only when materials are marked for counting (extend); Close Shift always prints its report (include)."),
    ("B", diagram_b, "Sales and orders. Deduct Stock is reused by two use cases (include). Apply Promotion, Hold Order and "
     "Verify Transfer Payment run only under a condition (extend). The INBYTE Platform sends the incoming orders."),
    ("C", diagram_c, "Menu, inventory and purchasing. All nine goals belong to the Owner."),
    ("D", diagram_d, "Administration and integration. Sync Menu and Reports is started by the system timer and uses the INBYTE Platform, "
     "like “Send Due-Date Reminder” with the Email Service in the tutorial."),
]
