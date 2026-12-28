"""The dashboard, driven through Streamlit's own test runner with a scripted model."""

import pytest
from conftest import ScriptedModel, reply
from test_cases import rows, said, tickets, where

from shramii import config, replies, runner, views

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest


@pytest.fixture
def app(demo_day, monkeypatch):
    monkeypatch.setattr(views, "DOUBLE_CLICK_SECONDS", 0, raising=False)

    def start(*replies):
        model = ScriptedModel(*replies)
        monkeypatch.setattr(runner, "default_model", lambda: model)
        page = AppTest.from_file(str(config.ROOT / "app.py"), default_timeout=60).run()
        assert not page.exception
        return page

    return start


def click(page, label_start):
    button = next(b for b in page.button if b.label.startswith(label_start))
    page = button.click().run()
    assert not page.exception
    return page


def say(page, text):
    page.text_input[0].input(text)
    return click(page, "Send")


def call(page, visit_id):
    page.selectbox(key="visit").select(visit_id).run()
    return click(page, "Start call")


def go(page, section):
    page.session_state["section"] = section
    page = page.run()
    assert not page.exception
    return page


def drawn(page):
    """Everything the page draws as HTML: the board, the tables and the last decision."""
    return "".join(block.proto.body for block in page.get("html"))


def spoken(page):
    return [m.markdown[0].value if m.markdown else m.text[0].value for m in page.chat_message]


def test_v07_from_the_first_ring_to_the_new_slot(app):
    page = app(reply(intent="reschedule", appliance="geyser", problem="not heating", time_phrase="subah 9 baje",
                     requested_window="09:00"),
               said("confirm", time_phrase="woh theek hai", requested_window="16:00"))
    page = click(call(page, "V07"), "3")
    page = say(page, "Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho?")
    assert "shaam 4 se 6 baje" in spoken(page)[-1] and where("V07") == ("booked", "Asha", "14:00")  # no-shortcuts: allow the user's approved patch says times aloud, not 16:00
    page = say(page, "Haan, woh theek hai")
    assert where("V07") == ("confirmed", "Bala", "16:00") and where("W03") == ("booked", "Asha", "14:00")
    assert '<div class="slip confirmed chosen just"><b>V07</b> <span>Confirmed</span><span class="note">(was open, on the call)' in drawn(page)
    assert '<b>W03</b> <span>Booked</span><span class="note">(was V07)' in drawn(page)  # the board shows both moves at once
    assert any("V07 now: Confirmed, 16:00" in c.value for c in page.caption)
    page = click(page, "No answer")
    assert any("The call has ended" in i.value for i in page.info)


def test_a_person_resolves_v02(app):
    page = app()
    page = click(click(call(page, "V02"), "7"), "7")
    assert where("V02")[0] == "held"
    page = click(go(page, "Human review"), "Confirm the visit")
    assert where("V02") == ("confirmed", "Bala", "09:00") and tickets("V02")[0]["status"] == "resolved"
    assert any("Bala 09:00: V02 held → V02 confirmed" in m.value for m in page.markdown)


def test_two_tabs_pressing_the_same_button_send_one_event(app):
    first, second = call(app(), "V02"), call(app(), "V02")  # both drew the same event ID
    click(first, "7")
    second = click(second, "7")
    assert len(rows("SELECT 1 FROM call_responses")) == 1
    assert where("V02")[0] == "booked"
    assert spoken(second).count("Pressed 7") == 1


def test_a_slow_double_click_on_the_redrawn_button_is_ignored(app, monkeypatch):
    page = call(app(), "V02")
    monkeypatch.setattr(views, "DOUBLE_CLICK_SECONDS", 60)
    page = click(page, "7")
    page = click(page, "7")  # the page has been redrawn, so this button has a new event ID
    assert len(rows("SELECT 1 FROM call_responses")) == 1
    monkeypatch.setattr(views, "DOUBLE_CLICK_SECONDS", 0)
    click(page, "7")
    assert len(rows("SELECT 1 FROM call_responses")) == 2


def test_ticket_ids_restart_after_a_reset_but_event_ids_do_not(app):
    page = click(click(call(app(), "V02"), "7"), "7")  # ticket 1 belongs to V02
    page = click(click(page, "Reset demo day"), "Yes, reset")
    page = click(click(call(page, "V03"), "7"), "7")  # ticket 1 now belongs to V03
    click(go(page, "Human review"), "Confirm the visit")
    saved = rows("SELECT event_id, visit_id FROM call_responses WHERE kind = 'human_resolution'")
    run_id = rows("SELECT run_id FROM demo_run")[0]["run_id"]
    assert [r["visit_id"] for r in saved] == ["V03"] and saved[0]["event_id"].startswith(f"{run_id}:V03:human:")


def test_no_statement_would_print_streamlit_internals():
    """Seen in a screenshot: "a if x else b" as a statement put Streamlit's own help on the page."""
    import ast

    tree = ast.parse((config.ROOT / "app.py").read_text(encoding="utf-8"))
    loose = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Expr) and isinstance(n.value, (ast.IfExp, ast.Name))]
    assert loose == []


def test_reset_asks_first(app):
    page = click(click(call(app(), "V02"), "7"), "Reset demo day")
    assert len(rows("SELECT 1 FROM call_responses")) == 1  # nothing cleared yet
    page = click(page, "Keep it")
    assert len(rows("SELECT 1 FROM call_responses")) == 1
    click(click(page, "Reset demo day"), "Yes, reset")
    assert rows("SELECT 1 FROM call_responses") == []


def test_a_database_that_is_down_is_one_plain_sentence(app, monkeypatch):
    page = app()
    monkeypatch.setenv("DATABASE_URL", "postgresql://postgres:wrong@127.0.0.1:1/shramii")
    page.run()
    assert not page.exception
    assert [e.value for e in page.error] == ["PostgreSQL is not reachable. Start the databases, then reload this page."]


def test_the_full_day_asks_first_then_shows_the_final_schedule(app):
    page = click(click(call(app(), "V02"), "7"), "Run full day")
    assert len(rows("SELECT 1 FROM call_responses")) == 1  # nothing has run yet
    page = click(page, "Yes, run it")
    assert page.session_state["section"] == "Schedule"
    assert all(f"<b>{n}</b> {name}" in drawn(page) for n, name in ((6, "confirmed"), (4, "on hold"), (0, "booked"), (2, "open")))
    assert where("V07") == ("confirmed", "Bala", "16:00") and where("W01") == ("confirmed", "Asha", "11:00")
    assert any("6 confirmed, 4 on hold, 2 open" in s.value for s in page.success)


def test_the_evidence_shows_the_longest_saved_call(demo_day):
    runner.run_call("V02", model=ScriptedModel())
    runner.run_call("V01", script=[("key", "1")], model=ScriptedModel())
    runner.run_call("V08", script=[("key", "7"), ("key", "1"), ("key", "1")], model=ScriptedModel())
    shown = views.evidence()["call"]
    assert shown["visit_id"] == "V08" and len(shown["turns"]) == 3


def test_an_old_demo_day_asks_for_a_reset(app, monkeypatch):
    from shramii import seed

    page = app()
    day_after = seed.tomorrow() + seed.timedelta(days=1)
    monkeypatch.setattr(seed, "tomorrow", lambda: day_after)
    page = call(page, "V01")
    assert any("not tomorrow any more" in w.value for w in page.warning)
    page = call(click(page, "Yes, reset"), "V01")
    assert spoken(page)[0].endswith(replies.MENU)


def test_what_a_customer_types_is_never_html(app):
    page = click(call(app(said("needs_person")), "V01"), "1")
    page = say(page, "<img src=x onerror=alert(1)> <b>call me</b>")
    for section in ("Call simulator", "Human review", "Schedule", "Evaluation"):
        page = go(page, section)
        assert "<img" not in drawn(page) and "<b>call me" not in drawn(page)
    assert "&lt;img src=x" in drawn(go(page, "Human review"))


def test_the_chosen_visit_and_the_call_survive_a_look_at_another_section(app):
    page = go(go(click(call(app(), "V02"), "7"), "Schedule"), "Call simulator")
    assert page.selectbox(key="visit").value == "V02" and spoken(page).count("Pressed 7") == 1
    assert "To play the test case for V02" in drawn(page)


@pytest.mark.parametrize("section", ["Call simulator", "Schedule", "Human review", "Evaluation"])
def test_every_section_opens_on_a_fresh_day_and_after_a_full_day(app, section):
    page = go(app(), section)
    assert page.header and not page.error
    page = go(click(click(page, "Run full day"), "Yes, run it"), section)
    assert page.header and not page.error


def test_the_evidence_button_shows_both_queries(app):
    page = click(go(click(click(call(app(), "V02"), "7"), "7"), "Evaluation"), "Run both queries now")
    assert len(page.code) == 2 and "V02 pressed a wrong key twice." in drawn(page)


def test_an_old_result_message_goes_away_when_something_changes(app):
    """Seen in a screenshot: "6 confirmed, 4 on hold" stayed on the page after a person confirmed a held visit."""
    page = go(click(click(app(), "Run full day"), "Yes, run it"), "Human review")
    assert any("4 on hold" in s.value for s in page.success)
    page = click(page, "Confirm the visit")
    assert not any("4 on hold" in s.value for s in page.success) and "<b>3</b> on hold" in drawn(page)


def test_a_refusal_is_not_shown_for_another_visit(app):
    """Seen in the user's own picture: V05 was booked, but the page still said "This visit is on hold" about V01."""
    page = call(click(click(call(app(), "V01"), "7"), "7"), "V01")
    assert any("This visit is on hold" in w.value for w in page.warning)
    page.selectbox(key="visit").select("V05").run()
    assert not page.warning and any("V05 now: Booked" in c.value for c in page.caption)


def test_the_first_bubble_is_what_was_really_said(app):
    page = call(app(), "V02")
    opening = spoken(page)[0]
    assert "Shramii call desk" in opening and opening.endswith(replies.MENU)
    page = click(click(page, "7"), "7")
    assert spoken(page)[0] == opening == rows(
        "SELECT document->'turn'->>'agent' AS said FROM outbox WHERE document->>'event_id' LIKE '%%V02:1:1'")[0]["said"]
    assert spoken(go(page, "Human review"))[0] == opening


def test_the_hint_follows_the_open_question(app):
    none = dict(appliance=None, problem=None, landmark=None, time_phrase=None, requested_window=None)
    page = call(app(reply(**{**none, "appliance": "geyser", "problem": "not heating"}),
                    reply(**{**none, "landmark": "opposite the school"}),
                    said("confirm", time_phrase="4 PM", requested_window="16:00")), "V07")

    def hint():
        return page.text_input[0].placeholder

    seen = [hint()]
    page = click(page, "3")
    seen.append(hint())
    for words in ("Geyser is not heating", "Opposite the school", "4 PM please"):
        page = say(page, words)
        seen.append(hint())
    assert seen == ["Press 1, 2 or 3, or type what the customer says", "Example: Fridge is not cooling",
                    "Example: Near the temple, that time is fine", "Example: 2 PM", "Example: No, that is all"]
    page = click(page, "2")
    assert hint() == "Example: No, that was a mistake"


def test_every_open_question_has_a_hint():
    import re

    from shramii import labels

    source = (config.ROOT / "shramii" / "decision.py").read_text(encoding="utf-8")
    assert set(re.findall(r'pending="(\w+)"', source)) <= set(labels.HINTS)
