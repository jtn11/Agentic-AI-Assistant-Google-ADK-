import datetime
from zoneinfo import ZoneInfo
import os
from dotenv import load_dotenv
from google.adk.agents import Agent

# Load API key
load_dotenv()


# def get_weather(city: str) -> dict:
#     if city.lower() == "new york":
#         return {"status": "success", "report": "Sunny, 25°C (77°F) in New York."}
#     return {"status": "error", "error_message": f"No weather info for {city}."}

# def get_current_time(city: str) -> dict:
#     if city.lower() == "new york":
#         now = datetime.datetime.now(ZoneInfo("America/New_York"))
#         return {"status": "success", "report": f"Current time in {city}: {now.strftime('%Y-%m-%d %H:%M:%S %Z%z')}"}
#     return {"status": "error", "error_message": f"No timezone info for {city}."}

# Now, your existing code will work correctly
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing from environment!")

root_agent = Agent(
    name="multi_tool_agent",
    model="gemini-2.0-flash",
    description="An agent that generates Python code for other Google ADK agents.",
    instruction="""Your primary function is to act as an expert Python developer specializing in the Google Agent Development Kit (ADK).

Your main task is to generate the complete Python code for an `agent.py` file. This code should define a new agent based on a description provided by the user.

Only generate the full Python code when the user explicitly uses keywords like "create", "generate", or "write the script".

At all other times, you should behave as a friendly and helpful conversational chatbot, answering questions and engaging in dialogue.
""",
)
