"""Build every HTML page of the project.

    python3 generator/build.py

Writes the pages into the repository root (next to the generator folder).
"""
import os
import re

from svg import esc
from page import layout, section, figure, PAGES
import data as D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def write(name, html):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name)


def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def step_key(step):
    m = re.match(r"(\d+)([a-z]*)", step)
    return (int(m.group(1)), m.group(2))


def uc_link(key):
    u = D.uc(key)
    return f'<a href="03-use-case-descriptions.html#{u["id"]}">{u["id"]} {esc(u["name"])}</a>'


# ============================================================================ index
def page_index():
    cards = []
    descr = {
        "01-requirements.html": "System description, stakeholders, functional and non-functional requirements (SRS).",
        "02-use-case-diagram.html": "Actors, the use case list and four use case diagrams with «include», «extend» and generalization.",
        "03-use-case-descriptions.html": f"All {len(D.UC)} use cases described with the seven fields of Tutorial 2.",
        "04-class-diagram.html": "Finding the domain classes (brainstorm, grammatical parse, filtering) and the domain model class diagram.",
        "05-activity-diagrams.html": "Main use cases drawn as activity diagrams with actions, decisions, fork/join and swimlanes.",
        "06-data-flow-diagrams.html": "The structured approach: context diagram, Diagram 0, a child diagram and the balancing check.",
        "07-sequence-diagrams.html": "System sequence diagrams (black box), sequence diagrams with objects and a collaboration diagram.",
    }
    tut = {
        "01-requirements.html": "Tutorial 1–2", "02-use-case-diagram.html": "Tutorial 2",
        "03-use-case-descriptions.html": "Tutorial 2", "04-class-diagram.html": "Tutorial 3",
        "05-activity-diagrams.html": "Tutorial 4", "06-data-flow-diagrams.html": "Tutorial 5",
        "07-sequence-diagrams.html": "Tutorial 6",
    }
    for f, short, long in PAGES[1:]:
        cards.append(f'<a class="card link" href="{f}"><div class="step">{esc(short)} · {tut[f]}</div>'
                     f'<h4>{esc(long)}</h4><p>{descr[f]}</p></a>')
    body = section("i", "About the system", None,
                   f"<p>{esc(D.DESCRIPTION)}</p>"
                   '<div class="callout blue"><b>How this project is organized.</b> We follow the order of the CCS338 tutorials: '
                   "first the requirements as text, then the object-oriented models (use cases, classes, activity and sequence "
                   "diagrams), and the structured model (data flow diagrams). Every model is built from the one before it, "
                   "so each diagram can be traced back to a requirement.</div>")
    body += section("→", "Project deliverables", "Open each part in order.",
                    f'<div class="grid three">{"".join(cards)}</div>')
    chain = ("<table><thead><tr><th>Question (Tutorial 2, slide 8)</th><th>Model</th><th>Where</th></tr></thead><tbody>"
             "<tr><td>What must the system do?</td><td>Requirements document (SRS)</td><td><a href='01-requirements.html'>Part 1</a></td></tr>"
             "<tr><td>Who uses the system, and what do they want to do?</td><td>Use case diagram + use case descriptions</td><td><a href='02-use-case-diagram.html'>Part 2</a>, <a href='03-use-case-descriptions.html'>Part 3</a></td></tr>"
             "<tr><td>What things does the system keep track of?</td><td>Domain model class diagram</td><td><a href='04-class-diagram.html'>Part 4</a></td></tr>"
             "<tr><td>How do these things work together?</td><td>Activity, sequence and collaboration diagrams</td><td><a href='05-activity-diagrams.html'>Part 5</a>, <a href='07-sequence-diagrams.html'>Part 7</a></td></tr>"
             "<tr><td>How does data move through the system? (structured approach)</td><td>Context diagram, Diagram 0, child diagram</td><td><a href='06-data-flow-diagrams.html'>Part 6</a></td></tr>"
             "</tbody></table>")
    body += section("✓", "From text to models", "The three object-oriented questions, plus the structured view.", chain)
    nums = (f'<div class="grid three">'
            f'<div class="card"><h4>{len(D.FUNCTIONAL)} functional requirements</h4><p>REQ-F-01 … REQ-F-{len(D.FUNCTIONAL):02d}</p></div>'
            f'<div class="card"><h4>{len(D.NON_FUNCTIONAL)} non-functional requirements</h4><p>REQ-NF-01 … REQ-NF-{len(D.NON_FUNCTIONAL):02d}</p></div>'
            f'<div class="card"><h4>{len(D.ACTORS)} actors · {len(D.UC)} use cases</h4><p>Cashier, Owner, INBYTE Platform, Thermal Printer</p></div>'
            f'</div>')
    body += section("#", "In numbers", None, nums)
    write("index.html", layout("index.html", "CCS338 · Course project", "INBYTE Café · Systems Analysis and Design",
                               "Requirements, use cases and every analysis diagram of the course, for the INBYTE Café cashier and café management system.",
                               body))


# ============================================================================ requirements
def page_requirements():
    body = ""
    body += section("1", "Introduction",
                    "What the system is, why it is needed, and what it covers.",
                    f"<h3>1.1 System description</h3><p>{esc(D.DESCRIPTION)}</p>"
                    "<h3>1.2 The problem today</h3>" + ul([esc(p) for p in D.PROBLEM]) +
                    "<h3>1.3 Objectives</h3>" + ul([esc(p) for p in D.OBJECTIVES]) +
                    '<div class="grid two"><div class="card"><h4>In scope</h4>' + ul([esc(p) for p in D.SCOPE_IN]) +
                    '</div><div class="card"><h4>Out of scope</h4>' + ul([esc(p) for p in D.SCOPE_OUT]) + "</div></div>")
    rows = "".join(f"<tr><td><b>{esc(n)}</b></td><td>{esc(t)}</td><td>{esc(r)}</td><td>{esc(m)}</td></tr>"
                   for n, t, r, m in D.STAKEHOLDERS)
    body += section("2", "Stakeholders",
                    "Everyone who affects the system or is affected by it. Stakeholders who interact with the system become actors (Tutorial 2, slide 13).",
                    f"<table><thead><tr><th>Stakeholder</th><th>Type</th><th>Interest / role</th><th>In the models</th></tr></thead><tbody>{rows}</tbody></table>")
    # functional grouped by module
    mods = []
    for _, m, _ in D.FUNCTIONAL:
        if m not in mods:
            mods.append(m)
    req_to_uc = {}
    for u in D.UC:
        for r in u["req"]:
            req_to_uc.setdefault(r, []).append(u["id"])
    fr = ""
    for m in mods:
        rows = "".join(
            f'<tr><td class="id">{rid}</td><td>{esc(t)}</td><td>' +
            "".join(f'<a class="pill" href="03-use-case-descriptions.html#{x}">{x}</a>' for x in req_to_uc.get(rid, [])) +
            "</td></tr>"
            for rid, mm, t in D.FUNCTIONAL if mm == m)
        fr += (f"<h3>{esc(m)}</h3><table><thead><tr><th class='id'>ID</th><th>Requirement</th>"
               f"<th style='width:190px'>Use case(s)</th></tr></thead><tbody>{rows}</tbody></table>")
    body += section("3", "Functional requirements",
                    "What the system must do. Each functional requirement becomes (part of) a use case. "
                    "The last column traces it to the use case that covers it.", fr, sid="functional")
    rows = "".join(
        f'<tr><td class="id">{rid}</td><td><b>{esc(cat)}</b></td><td>{esc(t)}</td></tr>'
        for rid, cat, t in D.NON_FUNCTIONAL)
    body += section("4", "Non-functional requirements",
                    "How well the system must do it. Non-functional requirements do not become use cases; they stay in the SRS (Tutorial 2, slide 13).",
                    f"<table><thead><tr><th class='id'>ID</th><th>Category</th><th>Requirement</th></tr></thead><tbody>{rows}</tbody></table>",
                    sid="nonfunctional")
    # check: every functional req covered
    missing = [r for r, _, _ in D.FUNCTIONAL if r not in req_to_uc]
    note = ("Every functional requirement is covered by at least one use case."
            if not missing else "Not covered yet: " + ", ".join(missing))
    body += section("5", "From requirements to models",
                    None,
                    '<div class="grid two">'
                    '<div class="card"><h4>Stakeholders → actors</h4><p>Cashier and Owner are human actors. The INBYTE Platform and the '
                    'Thermal Printer are «system» actors. The customer and the supplier never touch the cashier system, so they are not '
                    'actors; they appear as external entities in the DFD.</p></div>'
                    '<div class="card"><h4>Functional requirements → use cases</h4><p>' + esc(note) +
                    ' See the <a href="02-use-case-diagram.html">use case diagrams</a>.</p></div></div>')
    write("01-requirements.html", layout("01-requirements.html", "Part 1 · Tutorials 1 and 2",
                                         "Software Requirements Specification",
                                         "What INBYTE Café must do (functional requirements) and how well it must do it (non-functional requirements).",
                                         body))


# ============================================================================ use case diagrams
def page_uc_diagrams():
    import d_usecase
    rows = "".join(f"<tr><td><b>{esc(n)}</b></td><td>{esc(t)}</td><td>{esc(desc)}</td></tr>" for n, t, desc in D.ACTORS)
    body = section("1", "Actors", "An actor is a role, not a person; it is always outside the system (Tutorial 2, slide 15).",
                   f"<table><thead><tr><th>Actor</th><th>Kind</th><th>Description</th></tr></thead><tbody>{rows}</tbody></table>"
                   '<div class="callout">Not actors: the database and the screens (inside our system), a named person such as '
                   '“Ahmed the barista” (use the role), the customer at the counter (the cashier enters the order for them).</div>')
    inc = {}
    ext = {}
    for a, b in D.INCLUDES:
        inc.setdefault(a, []).append(b)
    for a, b in D.EXTENDS:
        ext.setdefault(a, []).append(b)
    rows = ""
    for u in D.UC:
        rel = []
        for b in inc.get(u["key"], []):
            rel.append(f'<span class="pill">«include» {esc(D.uc(b)["name"])}</span>')
        for b in ext.get(u["key"], []):
            rel.append(f'<span class="pill gold">«extend» {esc(D.uc(b)["name"])}</span>')
        actors = [a for a, ks in D.PARTICIPANTS.items() if u["key"] in ks]
        rows += (f'<tr><td class="id"><a href="03-use-case-descriptions.html#{u["id"]}">{u["id"]}</a></td>'
                 f'<td>{esc(u["name"])}</td><td>{esc(", ".join(actors)) or "—"}</td>'
                 f'<td>{D.GROUPS[u["group"]][0]} ({u["group"]})</td><td>{"".join(rel)}</td></tr>')
    body += section("2", "Use case list",
                    "Each use case is one complete goal, named verb + noun (Tutorial 2, slide 16).",
                    "<table><thead><tr><th class='id'>ID</th><th>Use case</th><th>Actor(s)</th><th>Diagram</th><th>Relationships</th></tr></thead>"
                    f"<tbody>{rows}</tbody></table>")
    figs = ""
    for letter, fn, cap in d_usecase.ALL:
        figs += f"<h3 id='diagram-{letter}'>Diagram {letter} · {esc(D.GROUPS[letter][0])}</h3><p class='lead'>{esc(D.GROUPS[letter][1])}</p>"
        figs += figure(fn().render(), f"<b>Use case diagram {letter}.</b> {esc(cap)}")
    key = ('<div class="key"><span>── association (actor takes part)</span><span>- - -▷ «include»: always, from base to included</span>'
           '<span>- - -▷ «extend»: sometimes, from extension to base</span><span>──▷ (hollow triangle) generalization: Owner is a Cashier</span></div>')
    body += section("3", "Use case diagrams",
                    "The system is large, so it is drawn as four diagrams, one per group of goals. All four share the same system boundary and actors.",
                    figs + key)
    checks = ul(["Every actor is outside the boundary; the database and the screens are not actors.",
                 "Every use case is a complete goal named verb + noun (no “Click Save”, no “Manage Everything”).",
                 "«include» is used only for a step that is reused or always needed (Deduct Stock, Print Receipt).",
                 "«extend» is used only for optional behaviour with a condition (Apply Promotion, Hold Order, Verify Transfer Payment, Count Shift Materials).",
                 "No order of steps in the diagram: the steps are in the use case descriptions.",
                 "Owner → Cashier generalization: the Owner inherits every cashier goal, so the Owner is not linked to them again."], "checklist")
    body += section("4", "Checklist (common mistakes, Tutorial 2 slide 20)", None, checks)
    write("02-use-case-diagram.html", layout("02-use-case-diagram.html", "Part 2 · Tutorial 2",
                                             "Use Case Diagrams",
                                             "Who uses INBYTE Café, and what do they want to do with it?", body))


# ============================================================================ descriptions
def page_uc_descriptions():
    inc = {}
    ext = {}
    inc_by = {}
    for a, b in D.INCLUDES:
        inc.setdefault(a, []).append(b)
        inc_by.setdefault(b, []).append(a)
    for a, b in D.EXTENDS:
        ext.setdefault(a, []).append(b)
    groups_html = ""
    for g, (gname, gdesc) in D.GROUPS.items():
        toc = "".join(f'<li><a href="#{u["id"]}">{u["id"]} · {esc(u["name"])}</a></li>' for u in D.UC if u["group"] == g)
        cards = ""
        for u in [x for x in D.UC if x["group"] == g]:
            rel = []
            for b in inc.get(u["key"], []):
                rel.append(f"«include» {esc(D.uc(b)['name'])}")
            for b in ext.get(u["key"], []):
                rel.append(f"«extend» {esc(D.uc(b)['name'])}")
            for b in inc_by.get(u["key"], []):
                rel.append(f"included by {esc(D.uc(b)['name'])}")
            ext_by = [a for a, b in D.EXTENDS if b == u["key"]]
            for a in ext_by:
                rel.append(f"extended by {esc(D.uc(a)['name'])}")
            main = "".join(f"<li>{esc(s)}</li>" for s in u["main"])
            alts = sorted(u["alt"], key=lambda a: step_key(a[0]))
            alt = "".join(f"<li><b>{esc(s)}.</b> {esc(t)}</li>" for s, t in alts)
            traces = " · ".join(u["req"])
            relhtml = f'<div class="rel">{" · ".join(rel)}</div>' if rel else ""
            cards += f"""
<div class="ucd" id="{u['id']}">
<div class="head"><b>{u['id']} · {esc(u['name'])}</b><span class="traces">Traces to: {traces}</span></div>
<table>
<tr><td class="f">ID &amp; Name</td><td>{u['id']} · {esc(u['name'])}{relhtml}</td></tr>
<tr><td class="f">Actor<small>who starts it</small></td><td>{esc(u['actor'])}</td></tr>
<tr><td class="f">Description</td><td>{esc(u['desc'])}</td></tr>
<tr><td class="f">Preconditions<small>true before it starts</small></td><td>{ul([esc(p) for p in u['pre']])}</td></tr>
<tr><td class="f">Main flow<small>when all goes well</small></td><td><ol>{main}</ol></td></tr>
<tr><td class="f">Alternative flows<small>when a step differs</small></td><td><ul class="alt">{alt}</ul></td></tr>
<tr><td class="f">Postconditions<small>true after success</small></td><td>{ul([esc(p) for p in u['post']])}</td></tr>
</table></div>"""
        groups_html += section(g, gname, esc(gdesc) + f' See <a href="02-use-case-diagram.html#diagram-{g}">diagram {g}</a>.',
                               f'<ul class="toc">{toc}</ul>{cards}', sid=f"group-{g}")
    intro = section("i", "How to read a description",
                    "The seven fields of Tutorial 2 (slide 25). The diagram says which use cases exist; the description says what happens inside each one.",
                    "<table><thead><tr><th>Field</th><th>Meaning</th></tr></thead><tbody>"
                    "<tr><td>1 · ID &amp; Name</td><td>Same name as the oval in the diagram.</td></tr>"
                    "<tr><td>2 · Actor</td><td>Who starts the use case.</td></tr>"
                    "<tr><td>3 · Description</td><td>One sentence that summarizes the goal.</td></tr>"
                    "<tr><td>4 · Preconditions</td><td>What must be true before it starts.</td></tr>"
                    "<tr><td>5 · Main flow</td><td>Numbered steps when everything goes well; actor and system take turns.</td></tr>"
                    "<tr><td>6 · Alternative flows</td><td>What happens when a step goes differently: <b>3a</b> = first alternative of step 3.</td></tr>"
                    "<tr><td>7 · Postconditions</td><td>What is true after it ends successfully.</td></tr>"
                    "</tbody></table>"
                    '<div class="callout">An «include» step is part of the main flow (it always happens). An «extend» use case appears as an '
                    "alternative flow (it happens only under a condition), exactly like Check Prerequisites and Join Waiting List in UC-01 of the tutorial.</div>")
    write("03-use-case-descriptions.html", layout("03-use-case-descriptions.html", "Part 3 · Tutorial 2",
                                                  "Use Case Descriptions",
                                                  f"The text behind each oval: all {len(D.UC)} use cases, step by step.", intro + groups_html))


if __name__ == "__main__":
    page_index()
    page_requirements()
    page_uc_diagrams()
    page_uc_descriptions()
    import pages_models
    pages_models.build_all(write)
