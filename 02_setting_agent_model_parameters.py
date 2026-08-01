from agents import Agent, Runner,ModelSettings    #1
from dotenv import load_dotenv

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
   model_settings=ModelSettings(
        temperature=0.0,      #2
        max_tokens=150,       #3
        top_p=1.0,            #4
        frequency_penalty=0.5,
        presence_penalty=0.5,
    )
)

input = "learn about AI agents"    #5

result = Runner.run_sync(    #6
   agent,
   input=input,
)

print(result.final_output)    #7
