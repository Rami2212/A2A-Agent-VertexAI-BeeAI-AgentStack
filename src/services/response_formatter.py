def format_agent_answer(result: dict) -> str:
    if result.get("ok"):
        text = result.get("text", "").strip()
        if text:
            return text
        return "The agent returned an empty response."
    error = result.get("error", "Unknown error")
    return (
        "The request failed.\n\n"
        f"Error: `{error}`\n\n"
        "Check that your `A2A` concierge server is running and reachable."
    )

