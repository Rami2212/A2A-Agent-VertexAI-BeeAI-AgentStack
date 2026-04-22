import streamlit as st

def init_state() -> None:
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

def get_messages() -> list[dict]:
    return st.session_state.get("messages", [])

def add_message(role: str, content: str) -> None:
    st.session_state["messages"].append({"role": role, "content": content})

def clear_messages() -> None:
    st.session_state["messages"] = []

