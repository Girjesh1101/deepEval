
import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def execute_mcp_tool(arguments):

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.mcp.supplier_server"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                "search_suppliers",
                arguments=arguments
            )

            return result


def call_supplier_tool(arguments):
    return asyncio.run(execute_mcp_tool(arguments))


def extract_response(result):

    if result.isError:
        return None

    structured = getattr(result, "structuredContent", None)

    if structured is not None:
        return structured

    for content in result.content:
        if content.type == "text":
            return json.loads(content.text)

    raise AssertionError("No usable response returned by MCP")



def test_china_mobile_manufacurers_above_1b():

    result = call_supplier_tool({
        "industry": "Mobile Components",
        "country": "China",
        "company_type": "Manufacturer",
        "minimum_revenue": 1000000000
    })

    data = extract_response(result)
    print("data: ", data)
    assert data["total"] == 1
    assert data["results"][0]["id"] == 1