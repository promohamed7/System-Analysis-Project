"""Pages 4 to 7: class, activity, data flow and sequence diagrams."""
from svg import esc
from page import layout, section, figure


def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"


def build_all(write):
    import p_class
    p_class.build(write)
    import p_activity
    p_activity.build(write)
    import p_dfd
    p_dfd.build(write)
    import p_sequence
    p_sequence.build(write)
