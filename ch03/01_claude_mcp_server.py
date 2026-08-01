from mcp.server.fastmcp import FastMCP

# 创建 MCP Server
mcp = FastMCP("Research Tools")    #1

@mcp.tool()    #2
def get_research_sources() -> list[str]:
   """返回可用的研究资料来源。"""
   search_sources = [
       "Wikipedia",
       "Google",
       "YouTube",
   ]
   return search_sources