from typing import List

from agents import Agent, Runner,ModelSettings    #1
from dotenv import load_dotenv
from pydantic import BaseModel      #1

class ResearchPlanModel(BaseModel):     #2
    tasks: List[str]
    """A list of tasks to perform for research."""

load_dotenv()    #2

instructions = """    #3
You are a research planning assistant.

**TASK INSTRUCTIONS**
- You will be given a research topic.
- Your task is to provide a plan on how to research this topic.
- Output 5 concise tasks (5 words or less) to your plan.
"""

agent = Agent(    #4
   name="Research Planner",
   instructions=instructions,
   output_type=ResearchPlanModel,
)

input = "learn about AI agents"    #5

result = Runner.run_sync(    #6
   agent,
   input=input,
)

print(result.final_output)    #7
