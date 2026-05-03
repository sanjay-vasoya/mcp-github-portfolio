import asyncio
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.client.session import ClientSession

async def run_client():
    # 1. Define how to launch our server script
    server_params = StdioServerParameters(
        command="python3", 
        args=["server.py"], 
    )
    
    # 2. Open the standard input/output streams 🌊
    async with stdio_client(server_params) as (read_stream, write_stream):
        
        # 3. Start the MCP session over those streams 🤝
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            
            # 4. Call our specific tool! 🛠️
            print(f"Asking the MCP Server to fetch repos for 'user1'...")
            response = await session.call_tool(
                name="fetch_public_repos",
                arguments={"username": "github-username"}
            )
            
            # Print the data returned by the server
            print("\nServer Response:")
            print(response.content[0].text)

if __name__ == "__main__":
    asyncio.run(run_client())
