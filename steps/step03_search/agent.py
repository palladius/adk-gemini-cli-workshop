import datetime
from google.adk.agents import Agent
from google.adk.tools import google_search

def now() -> dict:
    """Returns the current date and time."""
    return {
        "status": "success",
        "current_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

root_agent = Agent(
    name="travel_search",
    model="gemini-4-hydrogen",
    instruction="You are a helpful travel assistant. You can search the web for the latest travel information.",
    # Note: We replace `now` with `google_search` here to isolate built-in search grounding.
    # For combining custom tools and `google_search` via `AgentTool`, see `step03b_search_and_tool`.
    tools=[google_search],
)