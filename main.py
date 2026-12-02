from server import mcp
from dotenv import load_dotenv

import os

load_dotenv()



from tools.github_tools import *

from ai_Repo_Understanding.aiIntegrationRepoWork import *


@mcp.tool()
def complete_repo_analysis(owner: str, repo: str, user_question: str) -> str:
    """
    Retrieve GitHub repository data and analyze it using Gemini.
    """

    repo_data = {
        "stats": get_repo_stats(owner, repo),
        "readme": read_readme_files(owner, repo),
        "commits": find_commit_history(owner, repo),
        "contributors": get_repo_contributors(owner, repo)
    }

    prompt = f"""
    User Question:
    {user_question}

    GitHub Repository Data:
    {repo_data}

    Analyze the provided data and answer the user's question.
    Do not invent information.
    """

    return writting_prompt_Github_data_structure(prompt)
        

if __name__== "__main__":
    mcp.run()