import os
import asyncio
from dotenv import load_dotenv

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain.chat_models import init_chat_model

# Load environment variables from .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
BRIGHT_DATA_API_TOKEN = os.getenv("BRIGHT_DATA_API_TOKEN")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not found in .env")

if not BRIGHT_DATA_API_TOKEN:
    raise RuntimeError("BRIGHT_DATA_API_TOKEN not found in .env")


async def run_agent():

    client = MultiServerMCPClient(
        {
            # 🧮 Math MCP Server
            "math": {
                "command": "python",
                "args": ["servers/mathserver.py"],
                "transport": "stdio",
            },

            # 🌤 Weather MCP Server
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            },

            # 🌐 Web Search MCP (Bright Data)
            "bright_data": {
                "command": "npx.cmd",
                "args": ["@brightdata/mcp"],
                "env": {
                    "API_TOKEN": BRIGHT_DATA_API_TOKEN
                },
                "transport": "stdio",
            },
        }
    )

    tools = await client.get_tools()

    model = init_chat_model(
        model="openai:gpt-4.1",
        api_key=OPENAI_API_KEY
    )

    agent = create_react_agent(
        model,
        tools,
        prompt="""
        You are a smart AI assistant.
        Use:
        - math tools for calculations
        - weather tools for weather queries
        - web tools for real-time information
        """
    )

    queries = [
        "What is (10 + 20) * 2?",
        "What is the weather in Tokyo?",
        "Who won IPL 2025?"
    ]

    for q in queries:
        response = await agent.ainvoke(
            {"messages": [{"role": "user", "content": q}]}
        )
        print(f"\nQ: {q}")
        print("A:", response["messages"][-1].content)


def main():
    asyncio.run(run_agent())


if __name__ == "__main__":
    main()
