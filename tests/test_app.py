"""The dashboard, driven through Streamlit's own test runner with a scripted model."""

import pytest
from conftest import ScriptedModel, reply
from test_cases import rows, said, tickets, where

from shramii import config, runner, views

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


def spoken(page):
    return [m.markdown[0].value if m.markdown else m.text[0].value for m in page.chat_message]


def test_v07_from_the_first_ring_to_the_new_slot(app):
    page = app(reply(intent="reschedule", appliance="geyser", problem="not heating", time_phrase="subah 9 baje",
                     requested_window="09:00"),
               said("confirm", time_phrase="woh theek hai", requested_window="16:00"))
    page = click(call(page, "V07"), "3")
    page = say(page, "Geyser garam nahi ho raha, school ke saamne, subah 9 baje aa sakte ho?")
    assert "16:00" in spoken(page)[-1] and where("V07") == ("booked", "Asha", "14:00")
    page = say(page, "Haan, woh theek hai")
    assert where("V07") == ("confirmed", "Bala", "16:00") and where("W03") == ("booked", "Asha", "14:00")
    assert any("V07: Confirmed (changed)" in table.value.to_string() for table in page.table)
    assert any("V07 now: Confirmed, 16:00" in c.value for c in page.caption)
    page = click(page, "No answer")
    assert any("The call has ended" in i.value for i in page.info)


def test_a_person_resolves_v02(app):
    page = app()
    page = click(click(call(page, "V02"), "7"), "7")
    assert where("V02")[0] == "held"
    page = click(page, "Confirm the visit")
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
    click(page, "Confirm the visit")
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
    assert [m.value for m in page.metric][1:] == ["6", "4", "2"]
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
    assert spoken(page)[0].startswith("Press 1")
