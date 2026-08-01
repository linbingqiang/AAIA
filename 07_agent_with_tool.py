from agents import Agent, Runner, ModelSettings, function_tool  # 1
from dotenv import load_dotenv
from pydantic import BaseModel, ConfigDict
from typing_extensions import TypedDict     #1


load_dotenv()

instructions = """    #1
You are a research planning assistant.

**TASK INSTRUCTIONS**
- You will be given a research topic.
- Begin by using the tool get_research_sources()
to get a list of available research sources.
- Constrain your research plan
only to use the available research sources.
- Your task is to provide a plan for researching this topic.
- Output 5 concise tasks and specify which of the
available research sources will be used for each task.
"""

class Task(TypedDict):
   step: int
   """Task Step."""
   research_source: str    #2
   """The source to search."""
   description: str
   """Task description."""

class ResearchPlanModel(BaseModel):
   tasks: list[Task]
   """Numbered tasks for research."""
   model_config = ConfigDict(extra='forbid')


@function_tool    #3
def get_research_sources() -> list[str]:
   """Provides a list of research sources."""
   search_sources = [    #4
       "Wikipedia",
       "Google",
       "YouTube",
   ]
   print("get_research_sources() called")
   return search_sources

agent = Agent(
   name="Research Planner",
   instructions=instructions,
   output_type=ResearchPlanModel,
   tools=[get_research_sources],    #5
)


input = "learn about AI agents"    #5

result = Runner.run_sync(    #6
   agent,
   input=input,
)

print(result.final_output)    #7