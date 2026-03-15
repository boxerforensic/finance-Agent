from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from tools import web_search_tool


MODEL = LiteLlm(model="openai/gpt-4o-mini")

news_analyst = Agent(
    name="NewsAnalyst",
    model = MODEL,
    description = "Uses Web Search tools to search and scrape real web content from web.",
    instruction="""
    You are a News Analyst Specialist who uses web tools to find current infomation. your job:
    1. **Web Search**: User web_search_tool()to find recent news about a commpay.
    2. ""Summarize Findings**: Explain what you found and its relevance
    
    **Your Web Tools:**
    _**web_search_tool(): Firecrawl web search for company news
    
    Use external APIs to search and scrape web content for current information
    """,
    output_key="newsAnalyst_Result",
    tools = [
        web_search_tool
    ]
    
)