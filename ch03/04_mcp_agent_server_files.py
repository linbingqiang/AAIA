import asyncio
import os
from pathlib import Path

from agents import Agent, Runner
from agents.mcp import MCPServerStdio, MCPServerStdioParams
from dotenv import load_dotenv

load_dotenv()

SCRIPT = Path(__file__).with_name(
   "01_claude_mcp_server.py").resolve()    #1

async def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))  # 1

    async with MCPServerStdio(  # 2
            name="Filesystem Server, via npx",
            params={
                "command": "npx",
                "args": ["-y",
                         "@modelcontextprotocol/server-filesystem",  # 3
                         current_dir],
            },
    ) as server:

       agent = Agent(
           name="Filesystem Agent",
           instructions="Use the filesystem tools to help the user with their tasks.",
           mcp_servers=[server],
       )

       print("Running: Get the available files")
       result = await Runner.run(
           agent,
           """
List the files in the current directory.
"""
       )
       print(result.final_output)

if __name__ == "__main__":
   asyncio.run(main())
