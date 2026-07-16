import httpx
import os
from dotenv import load_dotenv
from tools.github_tools import get_repo_stats, search_issue_open, search_issue_close, create_issue, summerize_pr, find_stale_issues, get_user_profile, get_repo_name, read_readme_files, find_repo_with_keyword, find_commit_history, get_repo_contributors

load_dotenv()

token = os.getenv("GITHUB_API_TOKEN")
url = "https://api.github.com/repos/microsoft/vscode"
headers = {"Authorization": f"token {token}"}

response = httpx.get(url, headers=headers)
data = response.json()

print("Name:", data["name"])
print("Stars:", data["stargazers_count"])
print("Forks:", data["forks_count"])
print("Language:", data["language"])
print("Open Issues:", data["open_issues_count"])

# 1
print("This is the Stats of Repo")
result_repo_stats = get_repo_stats("rupakkumar-76319", "MAD-1")
print(result_repo_stats)
# 2
print("\n------------------ This is the open issues of Repo ------------------\n")
result_search_issue_open= search_issue_open("microsoft", "vscode", "auth")
for issue in result_search_issue_open[:1]:
    print(issue)
# 3
print("\n------------------ This is the close issues of Repo ------------------\n")
result_search_issue_close= search_issue_close("microsoft", "vscode", "auth")
for issue in result_search_issue_close[:1]:
    print(issue)
# 4
print("\n------------------ This is the Create Issue of Repo ------------------\n")
result_repo_create_issue= create_issue("rupakkumar-76319", "to-do-List", "Test issue", "This is for only test.")
print(result_repo_create_issue)
# 5
print("\n------------------ This is the Summary of any repo ------------------\n")
result_repo_summary= summerize_pr("microsoft", "vscode", 323249)
print(result_repo_summary)
# 6
print("\n------------------ This is the stale issue of any repo ------------------\n")
result_repo_stale_issue= find_stale_issues("microsoft", "vscode", 1)
print(result_repo_stale_issue)
# 7
print("\n------------------ This is for fetching any details of user ------------------\n")
result_get_user_profile= get_user_profile("rupakkumar-76319")
print(result_get_user_profile)
# 8
print("\n------------------ This is for fetching all repos ------------------\n")
result_get_repo_name= get_repo_name("rupakkumar-76319")
print(result_get_repo_name)
# 9
print("\n------------------ This is for fetching README.md files ------------------\n")
result_read_readme_files= read_readme_files("rupakkumar-76319", "algorithmic_trading_backtester")
print(result_read_readme_files)
# 10
print("\n------------------ This is for fetching data by keywords ------------------\n")
result_find_repo_with_keyword= find_repo_with_keyword("algorithmic_trading_backtester")
print(result_find_repo_with_keyword)
# 11
print("\n------------------ This is for fetching the commit history ------------------\n")
result_find_commit_history= find_commit_history("rupakkumar-76319", "algorithmic_trading_backtester")
print(result_find_commit_history)

# 12
print("\n------------------ This is for finding the collaborators in any repo ------------------\n")
result_get_repo_contributors= get_repo_contributors("stefan-jansen", "alphalens-reloaded")
print(result_get_repo_contributors)

