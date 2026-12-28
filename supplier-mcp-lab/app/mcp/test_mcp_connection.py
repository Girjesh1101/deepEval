
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    server_params = StdioServerParameters(
        command="python",
        args=["-m", "app.mcp.supplier_server"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # Discover available tools
            tools = await session.list_tools()

            print("Available tools:")
            for tool in tools.tools:
                print(tool.name)

            # Call MCP tool
            result = await session.call_tool(
                "search_suppliers",
                arguments={
                    "industry": "Mobile Components",
                    "country": "China",
                    "company_type": "Manufacturer",
                    "minimum_revenue": 1000000000
                }
            )

            print("\nSupplier search result:")
            for content in result.content:
                if content.type == "text":
                    print(content.text)


if __name__ == "__main__":
    asyncio.run(main())
