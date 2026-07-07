import asyncio
import os

from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent


async def main():

    redmine_url = os.environ["REDMINE_URL"]
    redmine_api_key = os.environ["REDMINE_API_KEY"]
    llm_api_key = os.environ["GLM_API_KEY"]

    # ==========================
    # 1. 初始化 MCP Client
    # ==========================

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


    # 获取 MCP Tools
    tools = await client.get_tools()


    print("加载工具:")
    for tool in tools:
        print(tool.name)


    # ==========================
    # 2. 初始化 GLM-5.2
    # ==========================

    llm = ChatOpenAI(
        model="GLM-5.2",

        api_key=llm_api_key,

        base_url="https://api.scnet.cn/api/llm/v1",

        temperature=0
    )


    # ==========================
    # 3. 创建 LangGraph Agent
    # ==========================

    agent = create_react_agent(
        llm,
        tools
    )


    # ==========================
    # 4. 调用 Agent
    # ==========================

    result = await agent.ainvoke(
        {
            "messages": [
                (
                    "user",
                    "帮我查询Redmine编号3568的问题"
                )
            ]
        }
    )


    print("====================")
    print(
        result["messages"][-1].content
    )


asyncio.run(main())