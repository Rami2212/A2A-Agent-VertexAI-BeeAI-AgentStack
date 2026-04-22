import asyncio
from functools import lru_cache
from typing import Any

# Placeholder import for agent framework. Replace with actual import if needed.
# from agent_framework.a2a import A2AAgent
class A2AAgent:
    def __init__(self, name, url):
        self.name = name
        self.url = url
    async def run(self, prompt):
        # Simulate agent response
        return type('Result', (), {'text': f"Simulated response for: {prompt}"})()

@lru_cache(maxsize=8)
def _build_agent(name: str, url: str) -> A2AAgent:
    return A2AAgent(name=name, url=url)

async def _ask_async(prompt: str, agent_name: str, agent_url: str) -> dict:
    agent = _build_agent(name=agent_name, url=agent_url)
    result = await agent.run(prompt)
    text = getattr(result, "text", None)
    if text is None:
        text = str(result)
    return {
        "ok": True,
        "text": text,
        "raw": result,
    }

def ask_healthcare_agent(
    prompt: str,
    agent_name: str,
    agent_url: str,
    timeout_seconds: int = 120,
) -> dict:
    try:
        result = asyncio.run(
            asyncio.wait_for(
                _ask_async(
                    prompt=prompt,
                    agent_name=agent_name,
                    agent_url=agent_url,
                ),
                timeout=timeout_seconds,
            )
        )
        return result
    except Exception as exc:
        return {
            "ok": False,
            "text": "",
            "error": f"{type(exc).__name__}: {exc}",
        }

