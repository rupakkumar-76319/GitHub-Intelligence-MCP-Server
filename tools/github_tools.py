import os
import httpx # Needed in every tool to call GitHub API
from server import mcp
from datetime import datetime, timezone
import base64

GITHUB_TOKEN= os.getenv("GITHUB_API_TOKEN")

@mcp.tool()
def get_repo_stats(owner: str, repo: str):
    url= f"https://api.github.com/repos/{owner}/{repo}"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    try:
        response= httpx.get(url, headers= headers)
        response.raise_for_status()
        data= response.json()
        return {
            "name": data["name"],
            "description": data["description"],
            "language": data["language"],
            "stars": data["stargazers_count"],
            "forks": data["forks_count"] ,
            "watchers": data["watchers_count"],
            "last_updated": data["updated_at"]
        }
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}
    

@mcp.tool()
def search_issue_open(owner: str, repo: str, keyword: str, state: str= 'open'):
    url= "https://api.github.com/search/issues"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    params= {"q": f"{keyword} repo:{owner}/{repo} state:{state}"}
    try:
        response= httpx.get(url, headers= headers, params=params)
        response.raise_for_status()
        data= response.json()
        return[{
            "title": issue["title"],
            "number": issue["number"],
            "state": issue['state'],
            "description": issue['body'],
            "labels": [label["name"] for label in issue["labels"]]
        } for issue in data["items"] if "pull_request" not in issue ]
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def search_issue_close(owner: str, repo: str, keyword: str, state: str= 'closed'):
    url= "https://api.github.com/search/issues"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    params= {"q": f"{keyword} repo:{owner}/{repo} state:{state}"}
    try:
        response= httpx.get(url, headers= headers, params=params, timeout= 30.0)
        response.raise_for_status()
        data= response.json()
        return[{
            "title": issue["title"],
            "number": issue["number"],
            "state": issue['state'],
            "description": issue['body'],
            "labels": [label["name"] for label in issue["labels"]]
        } for issue in data["items"] if "pull_request" not in issue ]
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def create_issue(owner: str, repo: str, title: str, body: str= ""):
    url= f"https://api.github.com/repos/{owner}/{repo}/issues"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    json={"title": title, "body": body }
    try:
        response= httpx.post(url, headers=headers, json=json)
        response.raise_for_status()
        data= response.json()
        return {
            "status": "created",
            "issue_number": data['number'],
            "url": data["html_url"]
        }
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def summerize_pr(owner: str, repo: str, pr_number: int):
    url= f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}"
    headers={"Authorization":f"token {GITHUB_TOKEN}"}
    try:
        response= httpx.get(url, headers=headers, timeout=30.0)
        response.raise_for_status()
        data= response.json()
        return{
            "Author": data["user"]['login'],
            "Title" : data["title"],
            "Description": data["body"],
            "File Changed": data["changed_files"],
            "Line Added": data["additions"],
            "Line Removed": data["deletions"]
        }
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def find_stale_issues(owner: str, repo: str, days: int, max_page: int= 3):
    url= f"https://api.github.com/repos/{owner}/{repo}/issues"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    result= []
    page= 1
    now = datetime.now(timezone.utc)
    while True:
        params= {"state": 'open', 'per_page': 100, "page": page, "sort": "updated", "direction": "asc", }
        try:
            response= httpx.get(url, headers= headers, params= params, timeout= 30.0)
            response.raise_for_status()
            data= response.json()
            if not data:
                break
            for issue in data:
                if "pull_request" not in issue:
                    updated = datetime.fromisoformat(issue["updated_at"].replace("Z", "+00:00"))
                    diff = (now - updated).days
                    if diff >= days:
                        result.append({
                            "title": issue["title"],
                            "author": issue["user"]["login"],
                            "days_inactive": diff,
                            "url": issue["html_url"]
                        })
            page+= 1
            if max_page <= page:
                break
        except httpx.HTTPStatusError as e:
            return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
        except httpx.RequestError as e:
            return {"error": f"Network error: {str(e)}"}
        except (KeyError, TypeError) as e:
            return {"error": f"Unexpected response format: {str(e)}"}
    return result

@mcp.tool()
def get_user_profile(username: str):
    url= f"https://api.github.com/users/{username}"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    try:
        response= httpx.get(url, headers= headers)
        response.raise_for_status()
        data= response.json()
        return{
            "User Name": data['login'],
            "Author" : data["name"],
            "Bio": data["bio"],
            "Location": data["location"],
            "Total Repo": data["public_repos"],
            "Followers": data["followers"],
            "Following": data["following"],
            "Company": data["company"],
            "Website": data["blog"]
        }
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def get_repo_name(username: str):
    url= f"https://api.github.com/users/{username}/repos"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    params= {"per_page": 30, "page": 1}
    try:
        response= httpx.get(url, headers= headers, params= params)
        response.raise_for_status()
        data= response.json()
        return [{
            "Repositories Name": repo['name'],
            "Description": repo['description'],
            "Total number of stars": repo['stargazers_count'],
            "Language used": repo["language"],
            "Url": repo['html_url']
        } for repo in data]
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def read_readme_files(username: str, repo: str):
    url= f"https://api.github.com/repos/{username}/{repo}/readme"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    try:
        response= httpx.get(url, headers= headers)
        response.raise_for_status()
        data= response.json()
        encoded_content = data.get("content", "")
        decoded_content = base64.b64decode(encoded_content).decode("utf-8")
        return {
            "Content": decoded_content,
            "Name": data["name"],
            "Url": data["html_url"]
        } 
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def find_repo_with_keyword(keyword: str):
    url= f"https://api.github.com/search/repositories"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    params= {"q": keyword, "sort": "stars"}
    try:
        response= httpx.get(url, headers= headers, params= params, timeout= 30.0)
        response.raise_for_status()
        data= response.json()
        return {
            "Total Matches": data["total_count"],
                "repositories":[{
                "Repositories": repo["full_name"],
                "Description": repo["description"],
                "Total number of stars": repo['stargazers_count'],
                "Language used": repo["language"],
                "Keyword": repo["topics"],
                "Url": repo['html_url']
            }for repo in data["items"]]
        } 
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def find_commit_history(username: str, repo: str):
    url= f"https://api.github.com/repos/{username}/{repo}/commits"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    params= {"per_page": 30, "page": 1}
    try:
        response= httpx.get(url, headers= headers, params= params, timeout= 30.0)
        response.raise_for_status()
        data= response.json()
        return[{
            "Commit Message": commit["commit"]["message"],
            "Author": commit["commit"]["author"]["name"],
            "Date": commit["commit"]["author"]["date"],
            "url": commit["html_url"]
        } for commit in data]
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}

@mcp.tool()
def get_repo_contributors(owner: str, repo: str):
    url= f"https://api.github.com/repos/{owner}/{repo}/contributors"
    headers= {"Authorization": f"token {GITHUB_TOKEN}"}
    params= {"per_page": 30, "page": 1}
    try:
        response= httpx.get(url, headers= headers, params= params, timeout= 30.0)
        response.raise_for_status()
        data= response.json()
        return[{
            "Username": collaborator["login"],
            "Total Contributions": collaborator["contributions"],
            "Profile URL": collaborator["html_url"]
        } for collaborator in data]
    except httpx.HTTPStatusError as e:
        return {"error": f"GitHub API error {e.response.status_code}: {e.response.text[:200]}"}
    except httpx.RequestError as e:
        return {"error": f"Network error: {str(e)}"}
    except (KeyError, TypeError) as e:
        return {"error": f"Unexpected response format: {str(e)}"}
