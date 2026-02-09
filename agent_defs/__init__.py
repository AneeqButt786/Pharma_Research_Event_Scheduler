from agents import Agent
from services.schemas import PharmaEvents
from services.tools import extract_date

pharma_scheduler_agent = Agent(
    name="Pharma Research Scheduler",
    instructions="Extract pharma research meeting events from text. Include name, date (YYYY-MM-DD), participants, location, description. Use extract_date tool. Omit details if not mentioned.",
    tools=[extract_date],
    output_type=PharmaEvents,
    model="gpt-4o-mini",
)
