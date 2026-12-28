"""The parts of the dashboard that Streamlit has no widget for, as HTML. Styles are in dashboard.css.

Every value is escaped here, because much of it is what a customer typed.
"""

from html import escape

from shramii.labels import LANGUAGES, SLIP, UNDERSTOOD, WANTS


BRAND = '<p class="brand"><i class="icon" aria-hidden="true">headset_mic</i>shramii.</p>'


def page_head(section: str, date: str) -> str:
    return f'<div class="page-head"><h1>{escape(section)}</h1><p>{escape(date)}</p></div>'


def empty(title: str, text: str, icon: str) -> str:
    return (f'<div class="empty"><i class="icon" aria-hidden="true">{icon}</i>'
            f"<div><h2>{escape(title)}</h2><p>{escape(text)}</p></div></div>")


def _split(cell: str) -> tuple[str, str]:
    """ "V07 confirmed" becomes ("V07", "confirmed"), and "open" becomes ("", "open")."""
    visit_id, _, status = cell.rpartition(" ")
    return visit_id, status


def _slip(cell: str, start: str, chosen: bool, talking: bool, just_changed: bool, place: str | None) -> str:
    visit_id, status = _split(cell)
    old_id, old_status = _split(start)
    notes = []
    if cell != start:
        notes.append(f"was {old_id if old_id and old_id != visit_id else SLIP[old_status].lower()}")
    if chosen and talking:
        notes.append("on the call")
    classes = f"slip {status}" + " chosen" * chosen + " just" * just_changed
    return (f'<div class="{classes}">' + (f"<b>{escape(visit_id)}</b> " if visit_id else "") + f"<span>{SLIP[status]}</span>"
            + (f'<span class="place">{escape(place)}</span>' if place else "")
            + (f'<span class="note">({", ".join(notes)})</span>' if notes else "") + "</div>")


def board(grid: dict, start: dict | None = None, chosen: str | None = None, talking: bool = False, just_changed=(), places: dict | None = None,
          tall: bool = False, caption: str = "Schedule by time and technician") -> str:
    """One row per visit time, one column per technician. A changed slot says what it was, and the chosen visit is outlined."""
    start = start or grid
    head = "".join(f'<th scope="col">{escape(name)}</th>' for name in grid)
    rows = "".join(
        f'<tr><th scope="row">{window}</th>' + "".join(
            "<td>" + _slip(row[window], start[name][window], bool(chosen) and _split(row[window])[0] == chosen, talking,
                           (name, window) in just_changed, (places or {}).get(_split(row[window])[0])) + "</td>"
            for name, row in grid.items()) + "</tr>"
        for window in next(iter(grid.values())))
    return (f'<table class="board{" tall" * tall}"><caption>{escape(caption)}</caption>'
            f'<thead><tr><th scope="col">Time</th>{head}</tr></thead><tbody>{rows}</tbody></table>')


def tally(counts: dict) -> str:
    """The count of each status. It is also the key to the board's colours."""
    return '<ul class="tally">' + "".join(
        f'<li><i class="{name}"></i><b>{counts[name]}</b> {SLIP[name].lower()}</li>'
        for name in ("confirmed", "held", "booked", "open")) + "</ul>"


def facts(pairs: dict) -> str:
    return '<dl class="facts">' + "".join(f"<dt>{escape(k)}</dt><dd>{escape(str(v))}</dd>" for k, v in pairs.items()) + "</dl>"


def understood(turn: dict) -> str:
    """What the AI read in the last reply, or why it was not asked."""
    reply = turn["extracted"]
    if reply:
        shown = {"The customer wants to": WANTS[reply["intent"]]}
        shown |= {label: reply[name] for name, label in UNDERSTOOD.items() if reply[name]}
        shown |= {"Language": LANGUAGES[reply["language"]]}
        shown |= {"Danger reported": "Yes"} if reply["urgent"] else {}
        shown |= {"Asked for no more calls": "Yes"} if reply["opt_out"] else {}
        return facts(shown)
    if turn["outcome"]["action"] == "failed":
        return "<p>The AI could not read this reply, so a person will.</p>"
    if turn["outcome"]["action"] == "repeat_question":
        return "<p>Not needed: this was a greeting or a request for a language.</p>"
    if turn["kind"] == "text":
        return "<p>Not sent to the AI. The safety rules matched the customer's words first.</p>"
    return "<p>Not needed: this was a key press or silence.</p>"


def decided(outcome: dict) -> str:
    tickets = "".join(
        f'<p class="ticket {escape(t["priority"])}">{"Urgent ticket" if t["priority"] == "urgent" else "Ticket"} opened. '
        f'{"The visit waits for a person." if t["blocks_visit"] else "The visit is not blocked."}</p>' for t in outcome["tickets"])
    return f'<p class="reason">{escape(outcome["reason"])}</p>{tickets}'


def ticket_head(ticket: dict) -> str:
    urgent = ticket["priority"] == "urgent"
    wait = "The visit is on hold until this is resolved." if ticket["blocks_visit"] else "The visit is not blocked by this ticket."
    return (f'<h3>{escape(ticket["visit_id"])} <span class="tag {"urgent" if urgent else "normal"}">'
            f'{"Urgent" if urgent else "Normal"}</span></h3><p class="reason">{escape(ticket["reason"])}</p><p class="quiet">{wait}</p>')


def steps(script: dict | None) -> str:
    """What to press and say to play one of the test cases by hand."""
    if not script:
        return ""
    said = {"key": "Press <b>{}</b>", "text": "Say <q>{}</q>", "no_answer": "Press <b>No answer</b>"}
    lines = "".join(f"<li><span>{'Start a second call. ' if t.get('attempt', 1) > 1 else ''}{said[t['kind']].format(escape(t['value']))}</span></li>"
                    for t in script["turns"] if "suppressed" not in t["expect"])
    return f'<div class="steps"><h3>To play the test case for {escape(script["id"])}</h3><ol>{lines}</ol></div>'


def table(rows: list[dict], caption: str, empty: str = "-") -> str:
    """A plain table. A cell that holds a status or a test result is marked, always with its word."""
    marks = {**{word: name for name, word in SLIP.items()}, "PASS": "confirmed", "3/3": "confirmed", "FAIL": "urgent"}

    def cell(value) -> str:
        text = empty if value in (None, "") else str(value)
        return f'<td><span class="mark {marks[text]}">{escape(text)}</span></td>' if text in marks else f"<td>{escape(text)}</td>"

    head = "".join(f'<th scope="col">{escape(name)}</th>' for name in rows[0])
    body = "".join("<tr>" + "".join(cell(v) for v in row.values()) + "</tr>" for row in rows)
    return (f'<div class="scroll" tabindex="0"><table class="list"><caption>{escape(caption)}</caption>'
            f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>")
