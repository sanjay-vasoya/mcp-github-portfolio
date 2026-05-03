import httpx
from mcp.server.fastmcp import FastMCP

# 1. Create the server
mcp = FastMCP("GitHub_Portfolio_Server")

# 2. Define the tool
@mcp.tool()
def fetch_public_repos(username: str) -> str:
    """Fetches a list of public repositories for a given GitHub username."""
    url = f"https://api.github.com/users/{username}/repos"
    response = httpx.get(url)
    
    if response.status_code != 200:
        return f"Error: GitHub API returned status {response.status_code}"
        
    raw_data = response.json()
    
    # 🧹 Extracting only the necessary fields
    simplified_repos = [
        {
            "name": repo.get("name"),
            "html_url": repo.get("html_url"),
            "description": repo.get("description")
        }
        for repo in raw_data
    ]
    
    return str(simplified_repos)

# 3. Start the server
if __name__ == "__main__":
    mcp.run()
