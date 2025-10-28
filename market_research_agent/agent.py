import os

try:
    from dotenv import load_dotenv
    load_dotenv()

    MODEL_NAME = os.environ.get("GOOGLE_GENAI_MODEL", "gemini-2.0-flash")
except ImportError:
    print("Warning: python-dotenv not installed. Ensure API key is set or model is specified.")
    MODEL_NAME = "gemini-2.0-flash"

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search

from market_research_agent.instructions import (
    MARKET_ANALYSIS_AGENT_INSTRUCTIONS,
    COMPETITOR_ANALYSIS_AGENT_INSTRUCTIONS,
    CUSTOMER_PROFILE_AGENT_INSTRUCTIONS,
    SWOT_RECOMMENDATION_AGENT_INSTRUCTIONS,
    MARKET_RESEARCH_ORCHESTRATOR_INSTRUCTION
)

# Agent 1: Market Analysis
market_analysis_agent = LlmAgent(
    name="MarketAnalysis",
    model=MODEL_NAME,
    description="An agent that analyzes the overall market size, trends, and segments for a new product.",
    instruction=MARKET_ANALYSIS_AGENT_INSTRUCTIONS,
    tools=[google_search],
    output_key="market_analysis_summary"  # Save result to state
)

# Agent 2: Competitor Analysis
competitor_analysis_agent = LlmAgent(
    name="CompetitorAnalysis",
    model=MODEL_NAME,
    description="An agent that identifies and researches key competitors, their pricing, and strategies.",
    instruction=COMPETITOR_ANALYSIS_AGENT_INSTRUCTIONS,
    tools=[google_search],
    output_key="competitor_analysis_summary"  # Save result to state
)

# Agent 3: Customer Profile
customer_profile_agent = LlmAgent(
    name="CustomerProfile",
    model=MODEL_NAME,
    description="An agent that defines the target audience and creates detailed customer personas.",
    instruction=CUSTOMER_PROFILE_AGENT_INSTRUCTIONS,
    tools=[google_search],
    output_key="customer_profile_summary"  # Save result to state
)

# Agent 4: SWOT & Recommendation
swot_recommendation_agent = LlmAgent(
    name="SwotRecommendation",
    model=MODEL_NAME,
    description="An agent that synthesizes all research into a SWOT analysis and a final strategic recommendation.",
    instruction=SWOT_RECOMMENDATION_AGENT_INSTRUCTIONS,
    tools=[google_search],
    output_key="final_report_summary"  # This is the final piece
)


# The Orchestrator: A SequentialAgent
MarketResearchOrchestrator = SequentialAgent(
    name="MarketResearchAgent",
    description=MARKET_RESEARCH_ORCHESTRATOR_INSTRUCTION,
    sub_agents=[
        market_analysis_agent,
        competitor_analysis_agent,
        customer_profile_agent,
        swot_recommendation_agent,
    ]
)

# Set the root_agent variable for the ADK to pick up
root_agent = MarketResearchOrchestrator
