from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import asyncio
from dotenv import load_dotenv
load_dotenv()


async def main():
    client = MultiServerMCPClient({
        "math":{
            "command":"python",
            "args":["mathserver.py"],
            "transport":"stdio"
        },
        "weather":{
            "command":"python",
            "args":["weather.py"],
            "transport":"streamable-http"
        }
    })
    import os
    os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")
    tools=await client.get_tools()
    model=ChatGoogleGenerativeAI(model="gemini-3.8-flash")
    react_agent=create_react_agent(model,tools)
    math_response=react_agent.invoke({"messages":"What is the sum of 5 and 10?"})
    print(math_response)

asyncio.run(main())