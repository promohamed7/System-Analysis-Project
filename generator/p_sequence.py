"""Page 7: sequence and collaboration diagrams (Tutorial 6)."""
from svg import esc
from page import layout, section, figure
from pages_models import ul, table
import data as D
import d_sequence


def build(write):
    body = section("1", "Interaction diagrams",
                   "Which object sends which message to which object, and when? Two levels: first the system as a black box (SSD), then the objects inside it.",
                   table(["Step (Tutorial 6, slide 27)", "What we do", "Sell Counter Order"], [
                       ["1 · Choose one scenario", "One flow of the use case description.", "The main flow, alternatives as alt/opt"],
                       ["2 · Find the participants", "The actor, the objects from the domain classes, and a handler that receives the actor's requests.",
                        "Cashier, : CheckoutHandler, s : Shift, : Order, p : Product, m : RawMaterial, : Payment, : PrintQueue"],
                       ["3 · Add the messages", "Each step becomes one or more messages, top to bottom.", "8 steps → 14 messages"],
                       ["4 · Add the details", "Activations, dashed returns, create messages, alt / opt / loop.", "2 loops, 2 creates, 1 send"],
                   ]) +
                   figure(d_sequence.legend().render(min_width=640),
                          "<b>Message kinds.</b> Call = the sender waits · Return = the answer · Send = a signal, the sender goes on. "
                          "«create» is a dashed arrow into the head of the new object."))
    n = 2
    for sid, key, fn, cap in d_sequence.ALL:
        u = D.uc(key)
        kind = {"ssd": "System sequence diagram", "sd_": "Sequence diagram with objects", "col": "Collaboration diagram"}[sid[:3]]
        body += section(str(n), f"{kind} · {u['id']} {esc(u['name'])}", None,
                        figure(fn().render(min_width=700), f"<b>{kind}.</b> {esc(cap)} Gold tags = steps of {u['id']}."))
        n += 1
    checks = ul(["A return is a dashed line with an open arrowhead; a call is a solid line with a filled arrowhead.",
                 "Time runs down: every message is drawn below the one before.",
                 "Every alt operand has a guard in [ ], and the guards do not overlap.",
                 "Created objects (Order, Payment, SyncEvent) start lower, where the create arrow meets their head.",
                 "The SSD has only the actor(s) and : System: the inside of the system is hidden.",
                 "The collaboration diagram shows the same messages, numbered on the links."], "checklist")
    body += section(str(n), "Checklist (common mistakes, Tutorial 6)", None, checks)
    write("07-sequence-diagrams.html", layout("07-sequence-diagrams.html", "Part 7 · Tutorial 6",
                                              "Sequence and Collaboration Diagrams",
                                              "How the objects of INBYTE Café work together in time, for the main use cases.", body))
