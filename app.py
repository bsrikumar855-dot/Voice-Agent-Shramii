"""Shramii dashboard. It only shows data and calls runner functions: no booking rules here.

    streamlit run app.py
"""

import time
import uuid

import pandas as pd
import streamlit as st

from shramii import replies, runner, seed, views

STATUS = {"booked": "Booked, not confirmed", "confirmed": "Confirmed", "held": "On hold", "cancelled": "Cancelled",
          "open": "Open"}
COLOURS = {"Confirmed": "#d8f0dd", "On hold": "#fde6c8", "Open": "#e8eaed"}
WANTS = {"confirm": "Confirm or say yes", "cancel": "Cancel", "reschedule": "Change the time or day",
         "not_available": "Will not be home", "question": "Ask a question", "opt_out": "No more calls",
         "give_details": "Give details", "unclear": "Not clear"}
UNDERSTOOD = {"appliance": "Appliance", "problem": "Problem", "landmark": "Nearby place", "time_phrase": "Time, in their words",
              "requested_window": "Visit time", "other_day": "Another day", "question": "Question"}
LANGUAGES = {"en": "English", "hi": "Hindi", "hinglish": "Hinglish"}
ACTIONS = {"confirm": "Confirm the visit", "confirm_safe": "Checked and safe: confirm the visit",
           "cancel": "Cancel the visit", "close": "Close this ticket"}
CALL_REFUSED = {"suppressed": "This customer asked not to be called. The call was refused before dialling.",
                "held": "This visit is on hold. A person has to decide first: see Human review.",
                "cancelled": "This visit is cancelled, so there is nothing to call about."}


def attempt(action, *args):
    """Run one action. A failure becomes one plain sentence."""
    st.session_state.pop("problem", None)
    try:
        return action(*args)
    except Exception as error:
        st.session_state["problem"] = views.explain(error)
        return None


# Button handlers

def reset_day():
    if attempt(seed.seed):
        for key in ("call", "resolved", "confirm_reset", "evidence"):
            st.session_state.pop(key, None)


def start_call(visit_id: str):
    st.session_state.pop("refused", None)
    call = attempt(runner.start_call, visit_id)
    if call and call["status"] in CALL_REFUSED:
        st.session_state["refused"] = CALL_REFUSED[call["status"]]
        st.session_state.pop("call", None)
    elif call:
        st.session_state["call"] = call


def send(thread_id: str, event_id: str, kind: str, value: str | None = None):
    """event_id was fixed when the button was drawn, so a rerun or double click sends the same one."""
    value = st.session_state.get(f"text {event_id}", "").strip() if value is None else value
    if kind == "text" and not value:
        return
    pressed, when = st.session_state.get("last_press", (None, 0))
    if pressed == (thread_id, kind, value) and time.monotonic() - when < views.DOUBLE_CLICK_SECONDS:
        return  # the second half of a slow double click, on a button that was just redrawn
    turn = attempt(runner.send_turn, thread_id, event_id, kind, value)
    st.session_state["last_press"] = ((thread_id, kind, value), time.monotonic())
    if turn:
        open_now = turn.get("call_open", False)
        st.session_state["call"] = {**st.session_state["call"], "status": "waiting" if open_now else "ended",
                                    "next_event_id": turn.get("next_event_id", event_id)}


def resolve(ticket: dict, action: str, event_id: str):
    before = attempt(views.overview)
    result = before and attempt(runner.resolve, ticket["handoff_id"], action, event_id)
    if result:
        st.session_state.pop(f"ticket {ticket['event_id']}", None)  # a new click later is a new event
        st.session_state["resolved"] = {"reason": result["outcome"]["reason"], "refused": result["outcome"]["action"] == "ignored",
                                        "changes": views.changes(before["grid"], views.overview()["grid"])}


# Drawing helpers

def words(cell: str) -> str:
    """ "V07 confirmed" becomes "V07: Confirmed"."""
    visit_id, _, status = cell.rpartition(" ")
    return f"{visit_id}: {STATUS[status]}" if visit_id else STATUS[status]


def draw_grid(grid: dict, compare_with: dict | None = None):
    table = {tech: {w: words(cell) + (" (changed)" if compare_with and compare_with[tech][w] != cell else "")
                    for w, cell in row.items()} for tech, row in grid.items()}

    def colour(cell: str) -> str:
        shade = next((c for name, c in COLOURS.items() if name in cell), None)
        style = f"background-color: {shade}; color: #1f2328;" if shade else ""
        return style + ("font-weight: 700;" if "(changed)" in cell else "")

    st.table(pd.DataFrame(table).T.style.map(colour))


def draw_conversation(turns: list[dict], opening: bool = True):
    if opening:
        st.chat_message("assistant").write(replies.MENU)
    for turn in turns:
        if turn["kind"] == "human_resolution":
            continue
        heard = {"key": f"Pressed {turn['value']}", "no_answer": "(no answer, or hung up)"}.get(turn["kind"], turn["value"])
        st.chat_message("user").text(heard)
        if turn["outcome"]["reply"]:
            st.chat_message("assistant").write(turn["outcome"]["reply"])


def draw_understanding(turn: dict):
    reply, outcome = turn["extracted"], turn["outcome"]
    st.markdown("**What the AI understood**")
    if reply:
        shown = {"The customer wants to": WANTS[reply["intent"]]}
        shown |= {label: reply[name] for name, label in UNDERSTOOD.items() if reply[name]}
        shown |= {"Language": LANGUAGES[reply["language"]]}
        shown |= {"Danger reported": "Yes"} if reply["urgent"] else {}
        shown |= {"Asked for no more calls": "Yes"} if reply["opt_out"] else {}
        st.table(pd.DataFrame({"": shown.values()}, index=shown.keys()))
    elif outcome["action"] == "failed":
        st.write("The AI could not read this reply, so a person will.")
    elif turn["kind"] == "text":
        st.write("Not sent to the AI. The safety rules matched the customer's words first.")
    else:
        st.write("Not needed: this was a key press or silence.")

    faq = outcome.get("faq")
    if faq:
        st.markdown("**FAQ entry used**")
        st.write(faq["choice"] if faq["choice"] not in (None, "NONE") else "None. A person will follow up.")
        st.caption(faq["reason"])
    st.markdown("**Decision**")
    st.write(outcome["reason"])
    for ticket in outcome["tickets"]:
        blocking = "The visit waits for a person." if ticket["blocks_visit"] else "The visit is not blocked."
        st.write(f"Ticket opened ({ticket['priority']}). {blocking}")
    with st.expander("Raw JSON"):
        st.json({"ai_reply": reply, "outcome": outcome})


# Sections

def call_simulator():
    visits = views.visits_to_call()
    pick, button = st.columns([3, 1], vertical_alignment="bottom")
    visit_id = pick.selectbox("Visit", list(visits), format_func=lambda v: f"{v}, {visits[v]['name']}", key="visit")
    button.button("Start call", on_click=start_call, args=(visit_id,), type="primary", key="start")
    now = visits[visit_id]
    st.caption(f"{visit_id} now: {STATUS[now['status']]}" + (f", {now['window']}" if now["window"] else ", no slot"))
    if st.session_state.get("refused"):
        st.warning(st.session_state["refused"])
    call = st.session_state.get("call")
    if not call:
        st.info("Pick a visit and press Start call.")
        return

    turns = views.conversation(call["thread_id"])
    left, right = st.columns([3, 2], gap="large")
    with left:
        st.markdown(f"**Call with {call['visit_id']}, attempt {call['attempt']}**")
        draw_conversation(turns)
        if call["status"] == "waiting":
            event_id = call["next_event_id"]
            common = (call["thread_id"], event_id)
            columns = st.columns([1, 1, 1, 1, 3])
            for column, key in zip(columns, "1237"):
                column.button(key, on_click=send, args=(*common, "key", key), key=f"key {key} {event_id}")
            columns[4].button("No answer / hang up", on_click=send, args=(*common, "no_answer", ""), key=f"silence {event_id}")
            with st.form(f"form {event_id}", border=False):
                st.text_input("What the customer says", key=f"text {event_id}", placeholder="English, Hindi or Hinglish")
                st.form_submit_button("Send", on_click=send, args=(*common, "text"))
        else:
            st.info("The call has ended.")
    with right:
        if turns:
            draw_understanding(turns[-1])


def schedule(day: dict):
    start = views.starting_grid()
    st.subheader("Before the calls")
    draw_grid(start)
    st.subheader("Now")
    draw_grid(day["grid"], compare_with=start)
    left, right = st.columns(2, gap="large")
    with left:
        st.subheader("Waiting list")
        st.table(pd.DataFrame([{"Customer": w["waitlist_id"], "Accepts": w["accepts"], "Status": w["status"].title(),
                                "Reason": w["reason"] or "Waiting for a slot"} for w in day["waitlist"]]).set_index("Customer"))
    with right:
        st.subheader("Send a technician")
        st.caption("Confirmed visits only")
        rows = [{"Technician": r["technician"], "Time": r["starts"], "Visit": r["visit_id"], "Nearby place": r["landmark"]}
                for r in day["rows"] if r["status"] == "confirmed"]
        if rows:
            st.dataframe(pd.DataFrame(rows).fillna("-"), hide_index=True)
        else:
            st.write("No visit is confirmed yet.")
    with st.expander("Reason for every visit and open slot"):
        st.dataframe(pd.DataFrame([*day["visits"], *({"visit_id": f"{s['technician']} {s['starts']}", "status": "open",
                                                     "reason": s["reason"]} for s in day["open_slots"])]).fillna("Not called yet"),
                     hide_index=True, height="content")


def human_review():
    done = st.session_state.get("resolved")
    if done:
        show = st.warning if done["refused"] else st.success
        show(done["reason"])
        st.write("Schedule changes: " + ("; ".join(done["changes"]) or "none"))
    queue = views.review_queue()
    if not queue:
        st.info("Nothing is waiting for a person.")
    for ticket in queue:
        with st.container(border=True):
            st.markdown(f"**{'URGENT' if ticket['priority'] == 'urgent' else 'Normal'}: {ticket['visit_id']}**")
            st.write(ticket["reason"])
            st.caption("The visit is on hold until this is resolved." if ticket["blocks_visit"]
                       else "The visit is not blocked by this ticket.")
            if ticket["thread_id"]:
                with st.expander("Conversation"):
                    draw_conversation(views.conversation(ticket["thread_id"]))
            event_id = st.session_state.setdefault(
                f"ticket {ticket['event_id']}", f"{ticket['event_id'].split(':')[0]}:{ticket['visit_id']}:human:{uuid.uuid4().hex[:12]}")
            for column, action in zip(st.columns(max(3, len(ticket["actions"]))), ticket["actions"]):
                column.button(ACTIONS[action], on_click=resolve, args=(ticket, action, event_id),
                              key=f"{action} {ticket['handoff_id']} {event_id}")


def evaluation():
    latest = views.results()
    st.subheader("The eight cases, plus V01 and V10")
    if latest["rows"]:
        st.caption(f"{latest['title']}, from docs/results.md. Live means the real AI model.")
        st.dataframe(pd.DataFrame(latest["rows"]), hide_index=True, height="content")
    else:
        st.info("No results yet. Run: python -m shramii.cli evaluate")
    st.subheader("Database evidence")
    if st.button("Run both queries now", key="run_evidence"):
        st.session_state["evidence"] = attempt(views.evidence)
        if st.session_state["evidence"] is None:
            st.rerun()
    found = st.session_state.get("evidence")
    if found:
        st.markdown("**PostgreSQL: schedule by technician**")
        st.code(views.SCHEDULE_SQL, language="sql")
        st.dataframe(pd.DataFrame(found["schedule"]).fillna("-"), hide_index=True, height="content")
        st.markdown("**MongoDB: cases sent to a person**")
        st.code(views.HANDOFF_QUERY, language="javascript")
        st.dataframe(pd.DataFrame(found["handoffs"]), hide_index=True)
        st.markdown("**MongoDB: one saved call**")
        if found["call"]:
            st.json(found["call"], expanded=2)
        else:
            st.write("No call has been saved yet.")


def main():
    st.set_page_config(page_title="Shramii call desk", layout="wide")
    title, button = st.columns([5, 1], vertical_alignment="bottom")
    title.title("Shramii call desk")
    button.button("Reset demo day", on_click=lambda: st.session_state.update(confirm_reset=True), key="reset")
    if st.session_state.get("confirm_reset"):
        st.warning("This clears every call, ticket and booking change in the demo and loads the starting day again.")
        yes, no, _ = st.columns([1, 1, 4])
        yes.button("Yes, reset", on_click=reset_day, type="primary", key="reset_yes")
        no.button("Keep it", on_click=lambda: st.session_state.pop("confirm_reset"), key="reset_no")
    if st.session_state.get("problem"):
        st.error(st.session_state["problem"])
    try:
        day = views.overview()
        for column, (label, value) in zip(st.columns(4), [
                ("Service date", f"{day['service_date']:%d %b %Y}"), ("Confirmed", day["counts"]["confirmed"]),
                ("On hold", day["counts"]["held"]), ("Open slots", day["counts"]["open"])]):
            column.metric(label, value)
        calls, table, review, results = st.tabs(["Call simulator", "Schedule", "Human review", "Evaluation"])
        with calls:
            call_simulator()
        with table:
            schedule(day)
        with review:
            human_review()
        with results:
            evaluation()
    except Exception as error:  # a database went away while drawing the page
        st.error(views.explain(error))


main()
