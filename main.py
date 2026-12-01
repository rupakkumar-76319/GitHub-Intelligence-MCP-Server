from fastmcp import FastMCP
from dotenv import load_dotenv

import os

load_dotenv()

mcp= FastMCP(
    name= "GitHub Intelligence MCP Server",
    instructions= "You are a GitHub assistant. Use the available tools to search, summarize, and manage GitHub repositories."
)

from tools.github_tools import *

from ai_Repo_Understanding.aiIntegrationRepoWork import *

result= writting_prompt_Github_data_structure()


if __name__== "__main__":
    mcp.run()