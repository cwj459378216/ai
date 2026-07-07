import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():

    redmine_url = os.environ["REDMINE_URL"]
    redmine_api_key = os.environ["REDMINE_API_KEY"]

    client = MultiServerMCPClient(
        {
            "redmine": {
                "transport": "stdio",

                "command": "uvx",

                "args": [
                    "--from",
                    "mcp-redmine",
                    "mcp-redmine"
                ],

                "env": {
                    "REDMINE_URL": redmine_url,
                    "REDMINE_API_KEY": redmine_api_key
                }
            }
        }
    )


    tools = await client.get_tools()


    # 找到 redmine_request
    redmine_tool = None

    for tool in tools:
        if tool.name == "redmine_request":
            redmine_tool = tool


    if redmine_tool is None:
        raise Exception("没有找到 redmine_request")


    result = await redmine_tool.ainvoke(
        {
            "path": "/issues/7916.json",
            "method": "GET"
        }
    )


    print(result)


asyncio.run(main())