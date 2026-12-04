"""Shared page layout for every HTML file of the project."""
from svg import esc

PROJECT = "INBYTE Café"
COURSE = "CCS338 · Systems Analysis and Design"

PAGES = [
    ("index.html", "Home", "Overview"),
    ("01-requirements.html", "1 · Requirements", "Requirements (SRS)"),
    ("02-use-case-diagram.html", "2 · Use cases", "Use case diagrams"),
    ("03-use-case-descriptions.html", "3 · Descriptions", "Use case descriptions"),
    ("04-class-diagram.html", "4 · Classes", "Domain model class diagram"),
    ("05-activity-diagrams.html", "5 · Activity", "Activity diagrams"),
    ("06-data-flow-diagrams.html", "6 · DFD", "Data flow diagrams"),
    ("07-sequence-diagrams.html", "7 · Sequence", "Sequence and collaboration diagrams"),
]


def figure(svg, caption):
    return (f'<figure class="diagram"><div class="scroll">{svg}</div>'
            f'<figcaption>{caption}</figcaption></figure>')


def section(num, title, lead, body, sid=None):
    sid_attr = f' id="{sid}"' if sid else ""
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return (f'<section class="block"{sid_attr}><h2><span class="num">{num}</span>{title}</h2>'
            f'{lead_html}{body}</section>')


def layout(current, kicker, title, intro, body):
    nav = "".join(
        f'<a href="{f}" class="{"active" if f == current else ""}">{esc(short)}</a>'
        for f, short, _ in PAGES)
    idx = [p[0] for p in PAGES].index(current)
    prev_html = next_html = '<span style="flex:1"></span>'
    if idx > 0:
        f, _, long = PAGES[idx - 1]
        prev_html = f'<a href="{f}"><small>← Previous</small>{esc(long)}</a>'
    if idx < len(PAGES) - 1:
        f, _, long = PAGES[idx + 1]
        next_html = f'<a class="next" href="{f}"><small>Next →</small>{esc(long)}</a>'
    page_title = f"{title} · {PROJECT}" if current != "index.html" else f"{PROJECT} · Systems Analysis and Design"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page_title)}</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="topbar"><div class="inner">
<a class="brand" href="index.html">INBYTE <span>Café</span> · SAD Project</a>
<nav>{nav}</nav>
</div></header>
<div class="hero"><div class="inner">
<div class="kicker">{esc(kicker)}</div>
<h1>{esc(title)}</h1>
<p>{intro}</p>
</div></div>
<main>
{body}
<div class="pager">{prev_html}{next_html}</div>
</main>
<footer>{esc(COURSE)} · Course project: {esc(PROJECT)} cashier and café management system</footer>
</body>
</html>
"""
