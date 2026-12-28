"""The microphone and the agent's voice in the call simulator. Everything still goes through the path that typed text takes.

Session keys: "voice" (the switch), "to_say" (the last reply, and whether it has been played), "voice_note", "mic_tries".
"""

import logging

import streamlit as st

from shramii import voice

log = logging.getLogger(__name__)
NOT_HEARD = "I did not hear that. Please speak again or type."
NOT_LISTENED = "Listening did not work just now. Please speak again or type."
NOT_SPOKEN = "The voice did not work just now. The reply is written above."
TOO_LONG = "That was 30 seconds or longer. Please say it in a shorter sentence, or type."


def is_on() -> bool:
    return bool(st.session_state.get("voice"))


def will_say(make_parts, *args):
    """Remember what to say. It is spoken after the page is drawn, so the words are on the screen first."""
    if is_on():
        st.session_state["to_say"] = {"make_parts": make_parts, "args": args, "clip": None, "failed": False, "played": False}


def play_reply(slot):
    """Speak the last reply once. Drawn again after a refresh or a button press, the player stays but keeps quiet."""
    line = st.session_state.get("to_say")
    if not is_on() or not line:
        return
    if line["clip"] is None and not line["failed"]:  # a run that was interrupted here gets another chance
        with slot, st.spinner("Preparing the voice..."):
            try:
                line["clip"] = voice.say_aloud(line["make_parts"](*line["args"]))
            except Exception as error:  # no key, no network, or a refusal: the call goes on in text, and the page says so
                log.warning("speaking failed: %s", type(error).__name__)
                line["failed"] = True
    if line["clip"] is None:
        slot.caption(NOT_SPOKEN)
        return
    slot.audio(line["clip"], format="audio/wav", autoplay=not line["played"])
    line["played"] = True


def microphone(thread_id: str, event_id: str, last: dict, send):
    """One recording is one turn. Its key changes before it is used, so it can never be sent twice."""
    if not is_on():
        return
    tries = st.session_state.get("mic_tries", 0)
    recording = st.audio_input("Speak as the customer", key=f"mic {event_id} {tries}")
    if st.session_state.get("voice_note"):
        st.warning(st.session_state["voice_note"])
    if recording is None:
        return
    st.session_state["mic_tries"] = tries + 1
    st.session_state.pop("voice_note", None)
    heard, note = "", NOT_HEARD
    with st.spinner("Listening..."):
        try:
            heard = voice.listen(recording.getvalue())
        except voice.TooLong:
            note = TOO_LONG
        except Exception as error:  # shown to the person as a note; no turn is used
            log.warning("listening failed: %s", type(error).__name__)
            note = NOT_LISTENED
    if heard and voice.needs_the_word(heard, last.get("pending"), last.get("check")):
        language = voice.reply_parts(last)[-1][1]
        st.session_state["voice_note"] = f"Heard: {heard}. {voice.SAY_CANCEL[language]}"
        will_say(lambda: [(voice.SAY_CANCEL[language], language)])  # no turn is used and nothing is saved
    elif heard:
        kind, value = voice.as_typed(heard, last.get("pending", "menu"), last.get("check"))
        st.caption(f"Heard: {heard}")
        with st.spinner("The agent is answering"):
            send(thread_id, event_id, kind, value)
    else:
        st.session_state["voice_note"] = note
    st.rerun()
