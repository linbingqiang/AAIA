import asyncio
from pathlib import Path

from agents import Agent, Runner
from agents.mcp import MCPServerStdio, MCPServerStdioParams, MCPServerSse
from dotenv import load_dotenv

load_dotenv()

SCRIPT = Path(__file__).with_name(
   "01_claude_mcp_server.py").resolve()    #1

async def main():
    async with MCPServerSse(  # 1
            name="SSE Python Server",
            params={
                "url": "http://localhost:8000/sse",  # 2
            },
    ) as research_server:

       agent = Agent(
           name="Assistant",
           instructions="Use the research tools to perform research.",
           mcp_servers=[research_server],
       )

       print("Running: Get the available research sources")

       result = await Runner.run(
           agent,
           "Get the available research sources"
       )

       print(result.final_output)    #3

if __name__ == "__main__":
   asyncio.run(main())
