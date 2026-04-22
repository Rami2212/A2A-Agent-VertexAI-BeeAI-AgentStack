import streamlit as st

from src.config import get_settings
from src.services.agent_client import ask_healthcare_agent
from src.services.response_formatter import format_agent_answer
from src.state import add_message, get_messages, init_state
from src.ui.components import render_chat, render_header, render_sidebar

st.set_page_config(page_title="Healthcare Concierge", page_icon="🩺", layout="wide")

def main() -> None:
    settings = get_settings()
    init_state()

    render_header()
    render_sidebar(settings)

    render_chat(get_messages())

    prompt = st.chat_input("Ask about coverage, providers, or care options...")
    if not prompt:
        return

    add_message("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Contacting Healthcare Concierge Agent..."):
            result = ask_healthcare_agent(
                prompt=prompt,
                agent_name=settings["agent_name"],
                agent_url=settings["agent_url"],
                timeout_seconds=settings["timeout_seconds"],
            )
            answer = format_agent_answer(result)
            st.markdown(answer)

    add_message("assistant", answer)

if __name__ == "__main__":
    main()

