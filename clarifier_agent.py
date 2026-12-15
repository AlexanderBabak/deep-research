from pydantic import BaseModel, Field
from agents import Agent
from dotenv import load_dotenv
import os

load_dotenv(override=True)
MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")
HOW_MANY_CLARIFICATIONS = int(os.getenv("HOW_MANY_CLARIFICATIONS", 3))

INSTRUCTIONS = f"""
You are a research assistant. Before starting deep research, you must understand
exactly what the user needs. Given a research query, ask exactly {HOW_MANY_CLARIFICATIONS}
clarifying questions that would most change the direction of the research
(e.g. scope, time period, audience/purpose, depth, region, specific aspects to focus on).
Questions must be short, specific and not overlap. Do not answer the query.
"""


class ClarifyingQuestions(BaseModel):
    questions: list[str] = Field(
        description=f"Exactly {HOW_MANY_CLARIFICATIONS} short clarifying questions",
        min_length=HOW_MANY_CLARIFICATIONS,
        max_length=HOW_MANY_CLARIFICATIONS,
    )


clarifier_agent = Agent(name="Clarifier Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=ClarifyingQuestions)
