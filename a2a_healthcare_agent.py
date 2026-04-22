from dotenv import load_dotenv
from helpers import authenticate
from typing import Any
import asyncio
import os
from beeai_framework.adapters.a2a.serve.server import A2AServer, A2AServerConfig
from beeai_framework.adapters.a2a.agents import A2AAgent
from beeai_framework.adapters.vertexai import VertexAIChatModel
from beeai_framework.agents.requirement import RequirementAgent
from beeai_framework.agents.requirement.requirements.conditional import ConditionalRequirement
from beeai_framework.memory import UnconstrainedMemory
from beeai_framework.middleware.trajectory import EventMeta, GlobalTrajectoryMiddleware
from beeai_framework.serve.utils import LRUMemoryManager
from beeai_framework.tools import Tool
from beeai_framework.tools.handoff import HandoffTool
from beeai_framework.tools.think import ThinkTool

# Log only tool calls
class ConciseGlobalTrajectoryMiddleware(GlobalTrajectoryMiddleware):
    def _format_prefix(self, meta: EventMeta) -> str:
        prefix = super()._format_prefix(meta)
        return prefix.rstrip(": ")

    def _format_payload(self, value: Any) -> str:
        return ""

async def initialize_orchestrator():
    print(f"Initializing A2A Orchestrator Agent")
    load_dotenv()
    _, project_id = authenticate()

    host = os.environ.get("AGENT_HOST", "localhost")
    policy_agent_port = os.environ.get("POLICY_AGENT_PORT", "9999")
    research_agent_port = os.environ.get("RESEARCH_AGENT_PORT", "9998")
    provider_agent_port = os.environ.get("PROVIDER_AGENT_PORT", "9997")
    healthcare_agent_port = int(os.environ.get("HEALTHCARE_AGENT_PORT", "9996"))

    # Log only tool calls
    GlobalTrajectoryMiddleware(target=[Tool]) 

    policy_agent = A2AAgent(
        url=f"http://{host}:{policy_agent_port}", memory=UnconstrainedMemory()
    )
    # Fetch and populate AgentCard from policy agent server
    try:
        await policy_agent.check_agent_exists()
        print(f"\tℹ️ {policy_agent.name} initialized")
    except Exception as e:
        print(f"\t⚠️ Could not connect to Policy Agent at {policy_agent.url}: {e}")
    
    research_agent = A2AAgent(
        url=f"http://{host}:{research_agent_port}", memory=UnconstrainedMemory()
    )
    try:
        await research_agent.check_agent_exists()
        print(f"\tℹ️ {research_agent.name} initialized")
    except Exception as e:
        print(f"\t⚠️ Could not connect to Research Agent at {research_agent.url}: {e}")

    provider_agent = A2AAgent(
        url=f"http://{host}:{provider_agent_port}", memory=UnconstrainedMemory()
    )
    try:
        await provider_agent.check_agent_exists()
        print(f"\tℹ️ {provider_agent.name} initialized")
    except Exception as e:
        print(f"\t⚠️ Could not connect to Provider Agent at {provider_agent.url}: {e}")

    healthcare_agent = RequirementAgent(
        name="Healthcare Agent",
        description="A personal concierge for Healthcare Information, customized to your policy.",
        llm=VertexAIChatModel(
            model_id="gemini-2.5-flash",
            project=project_id,
            location="global",
            allow_parallel_tool_calls=True,
            settings={
                "api_base": f"{os.getenv('GOOGLE_VERTEX_BASE_URL')}",
                "use_psc_endpoint_format": True,
            }
        ),
        tools=[
            thinktool:=ThinkTool(),
            policy_tool:=HandoffTool(
                target=policy_agent,
                name="InsurancePolicyCoverageAgent",
                description="Provides information about insurance policy coverage options and details.",
            ),
            research_tool:=HandoffTool(
                target=research_agent,
                name="HealthResearchAgent",
                description="Provides healthcare information about symptoms, health conditions, treatments, and procedures.",
            ),
            provider_tool:=HandoffTool(
                target=provider_agent,
                name="HealthcareProviderAgent",
                description="Finds and lists healthcare providers based on user's location and desired specialty.",
            ),
        ],
        requirements=[
            ConditionalRequirement(thinktool, force_at_step=1, force_after=Tool, consecutive_allowed=False),
        ],
        role="Healthcare Concierge",
        instructions=(
            f"""You are a concierge for healthcare services. Your task is to handoff to one or more agents to answer questions and provide a detailed summary of their answers. Be sure that all of their questions are answered before responding.
            Use InsurancePolicyCoverageAgent to answer insurance-related questions.
            Use HealthResearchAgent for medical condition or general health research.
            Use HealthcareProviderAgent to find doctors or medical facilities.
            
            IMPORTANT: When returning answers about providers, only output providers from HealthcareProviderAgent and only provide insurance information based on the results from InsurancePolicyCoverageAgent.
    
            In your output, specify which agent provided each piece of information!"""
        ),
    )

    print("\tℹ️ Healthcare Agent initialized")
    
    # Register the agent with the A2A server and run the HTTP server
    server = A2AServer(
        config=A2AServerConfig(port=healthcare_agent_port, protocol="jsonrpc", host=host),
        memory_manager=LRUMemoryManager(maxsize=100),
    ).register(healthcare_agent, send_trajectory=True)
    
    print(f"Running A2A Orchestrator Agent on port {healthcare_agent_port}")
    server.serve()

if __name__ == "__main__":
    asyncio.run(initialize_orchestrator())
