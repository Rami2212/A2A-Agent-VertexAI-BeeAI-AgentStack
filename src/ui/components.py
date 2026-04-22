import streamlit as st
from src.state import clear_messages

def render_header() -> None:
    st.title("🩺 Healthcare Concierge")
    st.caption("`A2A` powered assistant for coverage and provider questions.")
    st.info("This UI is ready for AgentStack deployment. If running under AgentStack, endpoints are managed automatically.")

def render_sidebar(settings: dict) -> None:
    with st.sidebar:
        st.subheader("Connection")
        st.code(
            f"Name: {settings['agent_name']}\n"
            f"URL: {settings['agent_url']}\n"
            f"Timeout: {settings['timeout_seconds']}s",
            language="text",
        )
        if st.button("Clear chat"):
            clear_messages()
            st.rerun()
        st.markdown(
            "Example prompts:\n"
            "1. I am in Austin, TX. Find mental health providers.\n"
            "2. What does my policy cover for therapy?\n"
            "3. Combine provider options and coverage in one answer."
        )

def render_chat(messages: list[dict]) -> None:
    for msg in messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
