"""Shramii dashboard. It only shows data and calls runner functions: no booking rules here.

    streamlit run app.py
"""

import time
import uuid

import streamlit as st

from shramii import config, day, runner, seed, views, voice, voice_desk
from shramii import page_parts as parts
from shramii.labels import ACTIONS, CALL_IN, CALL_REFUSED, HINTS, KEYS, SLIP, STATUS

SECTIONS = {"Call simulator": ":material/call:", "Schedule": ":material/calendar_month:", "Human review": ":material/person:",
            "Evaluation": ":material/fact_check:"}
AGENT, CUSTOMER, WARN = ":material/support_agent:", ":material/person:", ":material/warning:"


def attempt(action, *args):
    """Run one action. A failure becomes one plain sentence. Messages about the last action are out of date now."""
    for message in ("problem", "notice", "resolved", "voice_note"):
        st.session_state.pop(message, None)
    try:
        return action(*args)
    except Exception as error:
        st.session_state["problem"] = views.explain(error)
        return None


# Button handlers

def fresh_start(action) -> dict | None:
    """Run an action that reloads the demo, and forget everything the page showed before."""
    result = attempt(action)
    if result:
        for key in ("call", "resolved", "refused", "evidence", "notice", "last_grid", "to_say"):
            st.session_state.pop(key, None)
    return result


def run_full_day():
    report = fresh_start(day.run_day)
    if report:
        n = report["counts"]
        st.session_state["notice"] = (f"All {len(report['calls'])} calls are done and the day is closed: "
                                      f"{n['confirmed']} confirmed, {n['held']} on hold, {n['open']} open.")
        st.session_state["section"] = "Schedule"


# Buttons that clear the demo, so they ask first: label, warning, yes, action
ASK_FIRST = {
    "reset": ("Reset demo day", "This clears every call, ticket and booking change and loads the starting day again.",
              "Yes, reset", lambda: fresh_start(seed.seed)),
    "day": ("Run full day (scripted)", "This resets the demo, then plays every call with scripted customers and closes "
            "the day. It takes a few seconds.", "Yes, run it", run_full_day),
}


def answer(name: str | None):
    st.session_state.pop("asking", None)
    if name:
        ASK_FIRST[name][3]()


def start_call(visit_id: str):
    st.session_state.pop("refused", None)
    chosen = st.session_state.get("language", "saved")
    call = attempt(runner.start_call, visit_id, None, None, None if chosen == "saved" else chosen)
    if call and call["status"] in CALL_REFUSED:
        st.session_state["refused"] = (visit_id, CALL_REFUSED[call["status"]])
        if call["status"] == "out_of_date":
            st.session_state["asking"] = "reset"
        st.session_state.pop("call", None)
    elif call:
        st.session_state["call"] = call
        said = views.conversation(call["thread_id"])  # an open call goes on from its last reply
        voice_desk.will_say(*((voice.reply_parts, said[-1]["outcome"]) if said else (voice.opening_parts, call["agent_says"])))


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
        if turn["status"] == "ok" and turn["agent_reply"]:
            voice_desk.will_say(voice.reply_parts, turn["outcome"])


def resolve(ticket: dict, action: str, event_id: str):
    before = attempt(views.overview)
    result = before and attempt(runner.resolve, ticket["handoff_id"], action, event_id)
    if result:
        st.session_state.pop(f"ticket {ticket['event_id']}", None)  # a new click later is a new event
        st.session_state["resolved"] = {"reason": result["outcome"]["reason"], "refused": result["outcome"]["action"] == "ignored",
                                        "changes": views.changes(before["grid"], views.overview()["grid"])}


# Drawing helpers

def draw_conversation(turns: list[dict], opening: str | None = None):
    """The opening is what was really said: it is saved with the first turn, and before that the call has it."""
    opening = turns[0]["agent"] if turns else opening
    if opening:
        st.chat_message("assistant", avatar=AGENT).write(opening)
    for turn in turns:
        if turn["kind"] == "human_resolution":
            continue
        heard = {"key": f"Pressed {turn['value']}", "no_answer": "(no answer, or hung up)"}.get(turn["kind"], turn["value"])
        st.chat_message("user", avatar=CUSTOMER).text(heard)
        if turn["outcome"]["reply"]:
            st.chat_message("assistant", avatar=AGENT).write(turn["outcome"]["reply"])


def draw_board(today: dict, chosen: str | None = None, talking: bool = False):
    """Tomorrow's schedule. It stays beside the call and the tickets, so a change is seen as it happens."""
    st.header(f"Tomorrow, {today['service_date']:%d %B %Y}", anchor=False)
    st.html(parts.tally(today["counts"]))
    st.html(parts.board(today["grid"], start=views.starting_grid(), chosen=chosen, talking=talking,
                        just_changed=today["just_changed"]))


def draw_last_turn(turn: dict):
    outcome, faq = turn["outcome"], turn["outcome"].get("faq")
    st.header("After the last reply", anchor=False)
    st.subheader("Decision", anchor=False)
    st.html(parts.decided(outcome))
    st.subheader("What the AI understood", anchor=False)
    st.html(parts.understood(turn))
    if faq:
        st.subheader("FAQ entry used", anchor=False)
        st.html(parts.facts({"Entry": faq["choice"] if faq["choice"] not in (None, "NONE") else "None. A person will follow up.",
                             "Why": faq["reason"]}))
    with st.expander("Raw JSON"):
        st.json({"ai_reply": turn["extracted"], "outcome": outcome})


def draw_controls(call: dict, last: dict):
    """The customer's side of the call: the microphone when voice is on, keys, silence, or free text."""
    question = last.get("pending", "menu")
    event_id = call["next_event_id"]
    common = (call["thread_id"], event_id)
    voice_desk.microphone(*common, question, last.get("check"), send)
    with st.container(key="keypad", horizontal=True, gap="small"):
        for key, label in KEYS.items():
            st.button(label, on_click=send, args=(*common, "key", key), key=f"key {key} {event_id}")
        st.button("No answer / hang up", icon=":material/call_end:", on_click=send, args=(*common, "no_answer", ""),
                  key=f"silence {event_id}")
    with st.form(f"form {event_id}", border=False):
        with st.container(horizontal=True, vertical_alignment="bottom", gap="small"):
            st.text_input("What the customer says", key=f"text {event_id}", placeholder=HINTS[question])
            st.form_submit_button("Send", type="primary", on_click=send, args=(*common, "text"))
    st.html('<p class="thinking" role="status">The agent is answering</p>')  # shown by the stylesheet while a turn runs


# Sections

def call_simulator(today: dict):
    visits, call = views.visits_to_call(), st.session_state.get("call")
    turns = views.conversation(call["thread_id"]) if call else []
    left, right = st.columns([9, 11], gap="small")
    player = None
    with left.container(key="panel_call"):
        visit_id = st.selectbox("Visit to call", list(visits), format_func=lambda v: f"{v}, {visits[v]['name']}", key="visit")
        with st.container(horizontal=True, vertical_alignment="bottom", gap="small"):
            st.selectbox("Customer's language", list(CALL_IN), format_func=CALL_IN.get, key="language")
            st.button("Start call", icon=":material/call:", on_click=start_call, args=(visit_id,), key="start",
                      type="secondary" if call and call["status"] == "waiting" else "primary")
        now = visits[visit_id]
        with st.container(horizontal=True, vertical_alignment="center", gap="small"):
            st.caption(f"{visit_id} now: {STATUS[now['status']]}" + (f", {now['window']}" if now["window"] else ", no slot"))
            st.toggle("Voice", key="voice", help="Speak as the customer, and hear the agent. Typing and the keys still work.")
        about, why = st.session_state.get("refused", (None, ""))
        if about == visit_id:
            st.warning(why, icon=WARN)
        if call:
            st.header(f"Call with {call['visit_id']}, attempt {call['attempt']}", anchor=False)
            with st.container(key="transcript", height=260 if voice_desk.is_on() else 380, autoscroll=True):
                draw_conversation(turns, call["agent_says"])
            player = st.empty()
            if call["status"] == "waiting":
                draw_controls(call, turns[-1]["outcome"] if turns else {})
            else:
                st.info("The call has ended. Pick a visit to call next.")
        else:
            st.html(parts.empty("No call yet", "Press Start call. The agent reads its menu, and you answer as the customer with a "
                                "key or in your own words. The board changes as you talk.", icon="headset_mic"))
        st.html(parts.steps(views.case_script(call["visit_id"] if call else visit_id)) or "<span></span>")
    with right.container(key="panel_board"):
        talking = bool(call and call["status"] == "waiting")
        draw_board(today, chosen=call["visit_id"] if talking else visit_id, talking=talking)
        if turns:
            draw_last_turn(turns[-1])
    if player:
        voice_desk.play_reply(player)  # last, so the words and the board are on the screen before the sound is made


def schedule(today: dict):
    start = views.starting_grid()
    places = {r["visit_id"]: r["landmark"] for r in today["rows"] if r["visit_id"]}
    left, right = st.columns(2, gap="small")
    with left.container(key="panel_before"):
        st.header("Before the calls", anchor=False)
        st.html(parts.board(start, tall=True, caption="Schedule before the calls"))
    with right.container(key="panel_now"):
        st.header("Now", anchor=False)
        st.html(parts.board(today["grid"], start=start, just_changed=today["just_changed"], places=places,
                            tall=True, caption="Schedule now"))
    st.html(parts.tally(today["counts"]))
    left, right = st.columns(2, gap="small")
    with left.container(key="panel_send"):
        st.header("Send a technician", anchor=False)
        st.caption("Confirmed visits only")
        rows = [{"Technician": r["technician"], "Time": r["starts"], "Visit": r["visit_id"], "Nearby place": r["landmark"]}
                for r in today["rows"] if r["status"] == "confirmed"]
        if rows:
            st.html(parts.table(rows, "Confirmed visits"))
        else:
            st.write("No visit is confirmed yet. Call a customer, or run the full day.")
    with right.container(key="panel_waiting"):
        st.header("Waiting list", anchor=False)
        st.caption("In order. A freed slot goes to the first who accepts its time.")
        st.html(parts.table([{"Customer": w["waitlist_id"], "Accepts": w["accepts"], "Status": w["status"].title(),
                              "Reason": w["reason"] or "Waiting for a slot"} for w in today["waitlist"]], "Waiting list"))
    with st.expander("Reason for every visit and open slot"):
        st.html(parts.table([{"Visit or slot": v["visit_id"], "Status": SLIP[v["status"]], "Reason": v["reason"]} for v in today["visits"]]
                            + [{"Visit or slot": f"{s['technician']} {s['starts']}", "Status": SLIP["open"], "Reason": s["reason"]}
                               for s in today["open_slots"]], "Reasons", empty="Not called yet"))


def human_review(today: dict, queue: list[dict]):
    left, right = st.columns([9, 11], gap="small")
    with right.container(key="panel_board"):
        draw_board(today)
    with left.container(key="panel_tickets"):
        st.header("Waiting for a person", anchor=False)
        done = st.session_state.get("resolved")
        if done:
            show = st.warning if done["refused"] else st.success
            show(done["reason"])
            st.write("Schedule changes: " + ("; ".join(done["changes"]) or "none"))
        if not queue:
            st.html(parts.empty("Nothing is waiting", "A ticket appears here when the agent is unsure, a customer reports a danger, or "
                                "a question has no answer. To see one, call V02 and press 7 twice.", icon="task_alt"))
        for ticket in queue:
            with st.container(border=True, key=f"card_{ticket['handoff_id']}"):
                st.html(parts.ticket_head(ticket))
                event_id = st.session_state.setdefault(
                    f"ticket {ticket['event_id']}", f"{ticket['event_id'].split(':')[0]}:{ticket['visit_id']}:human:{uuid.uuid4().hex[:12]}")
                with st.container(horizontal=True, gap="small"):
                    for action in ticket["actions"]:
                        st.button(ACTIONS[action], on_click=resolve, args=(ticket, action, event_id),
                                  key=f"{action} {ticket['handoff_id']} {event_id}", type="secondary" if action == "cancel" else "primary")
                if ticket["thread_id"]:
                    with st.expander("Conversation"):
                        draw_conversation(views.conversation(ticket["thread_id"]))


def evaluation():
    latest = views.results()
    st.header("The eight cases, plus V01 and V10", anchor=False)
    if latest["rows"]:
        st.caption(f"{latest['title']}, from docs/results_raw.md. Live means the real AI model.")
        st.html(parts.table(latest["rows"], "Results of the latest run"))
    else:
        st.info("No results yet. Run: python -m shramii.cli evaluate")
    st.header("Database evidence", anchor=False)
    st.caption("Runs one PostgreSQL query and one MongoDB query on the demo day as it is now.")
    if st.button("Run both queries now", key="run_evidence"):
        st.session_state["evidence"] = attempt(views.evidence)
        if st.session_state["evidence"] is None:
            st.rerun()
    found = st.session_state.get("evidence")
    if found:
        st.subheader("PostgreSQL: schedule by technician", anchor=False)
        st.code(views.SCHEDULE_SQL, language="sql")
        st.html(parts.table(found["schedule"], "Schedule by technician"))
        st.subheader("MongoDB: cases sent to a person", anchor=False)
        st.code(views.HANDOFF_QUERY, language="javascript")
        if found["handoffs"]:
            st.html(parts.table([{k: d.get(k) for k in ("_id", "visit_id", "priority", "reason")} for d in found["handoffs"]],
                                "Cases sent to a person"))
        else:
            st.write("No case has been sent to a person yet.")
        st.subheader("MongoDB: the saved call with the most turns", anchor=False)
        if found["call"]:
            st.json(found["call"], expanded=2)
        else:
            st.write("No call has been saved yet.")


def draw_side(waiting: int):
    """The side menu: sections, and at the bottom the two buttons that restart the demo."""
    with st.sidebar:
        st.html(parts.BRAND)
        st.radio("Call desk", list(SECTIONS), key="section",
                 format_func=lambda s: f"{SECTIONS[s]} {s}" + (f" ({waiting})" if s == "Human review" and waiting else ""))
        with st.container(key="demo", gap="small"):
            st.caption("Demo controls")
            for name in ("day", "reset"):
                st.button(ASK_FIRST[name][0], on_click=lambda n=name: st.session_state.update(asking=n), key=name, width="stretch")


def draw_top(today: dict | None):
    """The section's name, the date, and anything the person has to know or answer first."""
    st.html(parts.page_head(st.session_state["section"], f"{today['service_date']:%d %B %Y}" if today else ""))
    asking = st.session_state.get("asking")
    if asking:
        st.warning(ASK_FIRST[asking][1], icon=WARN)
        with st.container(horizontal=True, gap="small"):
            st.button(ASK_FIRST[asking][2], on_click=answer, args=(asking,), type="primary", key="yes")
            st.button("Keep it", on_click=answer, args=(None,), key="no")
    if st.session_state.get("notice"):
        st.success(st.session_state["notice"])
    if st.session_state.get("problem"):
        st.error(st.session_state["problem"])


def main():
    st.set_page_config(page_title="Shramii call desk", page_icon=":material/support_agent:", layout="wide",
                       initial_sidebar_state="locked")
    st.html(config.ROOT / "shramii" / "dashboard.css")
    st.session_state.setdefault("section", next(iter(SECTIONS)))
    for choice in ("visit", "language", "voice"):
        if choice in st.session_state:
            st.session_state[choice] = st.session_state[choice]  # keep it while another section is open
    today, queue, down = None, [], None
    try:
        today, queue = views.overview(), views.review_queue()
    except Exception as error:
        down = error
    draw_side(len(queue))
    draw_top(today)
    try:
        if down:
            raise down
        today["just_changed"] = views.changed_slots(st.session_state.get("last_grid"), today["grid"])
        st.session_state["last_grid"] = today["grid"]
        {"Call simulator": lambda: call_simulator(today), "Schedule": lambda: schedule(today),
         "Human review": lambda: human_review(today, queue), "Evaluation": evaluation}[st.session_state["section"]]()
    except Exception as error:  # a database went away while drawing the page
        st.error(views.explain(error))


main()
