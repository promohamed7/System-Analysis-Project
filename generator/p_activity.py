"""Page 5: activity diagrams (Tutorial 4)."""
from svg import esc
from page import layout, section, figure
from pages_models import ul, table
import data as D
import d_activity


def build(write):
    body = section("1", "From the use case description to an activity diagram",
                   "Use case diagram = what · use case description = the steps as text · activity diagram = the same steps as a picture (Tutorial 4).",
                   table(["Step (Tutorial 4, slide 31)", "What we do", "Example: Sell Counter Order"], [
                       ["1 · Find the actions", "One action per step of the description, named verb + noun.", "8 main-flow steps → 9 actions"],
                       ["2 · Find the actors", "Each actor, and the system, gets a lane.", "Cashier, System"],
                       ["3 · Find the flow", "Initial node → actions → final nodes. Alternative flows become decisions with guards; parallel steps get a fork and a join.",
                        "2a, 5a, 6a → 3 decisions; the two prints → fork/join"],
                       ["4 · Add the swimlanes", "Put every action inside exactly one lane; crossing a lane is a hand-off.", "2 lanes, several hand-offs"],
                   ]))
    body += section("2", "The symbols", "Control flow only, as in the tutorial.",
                    figure(d_activity.legend().render(min_width=820),
                           "<b>Symbols.</b> Decision = one path (OR) · Fork = all paths (AND) · Merge does not wait · Join waits for every path."))
    n = 3
    for key, fn, cap in d_activity.ALL:
        u = D.uc(key)
        body += section(str(n), f"{u['id']} · {esc(u['name'])}",
                        f"Actor: {esc(u['actor'])}. Built from the <a href='03-use-case-descriptions.html#{u['id']}'>use case description</a>.",
                        figure(fn().render(min_width=640), f"<b>Activity diagram · {esc(u['name'])}.</b> {esc(cap)}"))
        n += 1
    checks = ul(["Every decision has a guard on every outgoing arrow; together the guards cover each case once.",
                 "Alternative paths meet in a merge (diamond), never in a join.",
                 "Every fork is closed by a join before the final node, so no parallel path is cut.",
                 "Every path ends in a final node: no arrow stops at an action.",
                 "Every action sits inside exactly one lane.",
                 "Numbers in gold = the step of the use case description (main or alternative flow)."], "checklist")
    body += section(str(n), "Checklist (common mistakes, Tutorial 4 slide 33)", None, checks)
    write("05-activity-diagrams.html", layout("05-activity-diagrams.html", "Part 5 · Tutorial 4",
                                              "Activity Diagrams",
                                              "How each main goal is reached: the steps, the choices, their order, and who does each step.", body))
