from google.genai import types
from google.adk.agents import Agent
from google.adk.tools import ToolContext
from google.adk.tools.agent_tool import AgentTool
from google.adk.models.lite_llm import LiteLlm
from .sub_agents.data_analyst import data_analyst
from .sub_agents.financial_analyst import financial_analyst
from .sub_agents.news_analyst import news_analyst
from .prompt import PROMPT

MODEL = LiteLlm("openai/gpt-5-nano")


async def save_advice_report(tool_context:ToolContext, summary:str, ticker:str):
    state = tool_context.state
    data_analyst_result = state.get("DataAnalyst_Result")
    finance_analyst_result = state.get("financialAnalyst_Result")
    news_analyst_result = state.get("newsAnalyst_Result")
    report = f"""
    #Excuteve summary and Advise:
    {summary}
    
    ## Data Analyst Report:
    {data_analyst_result}
    
    ## Financial Analyst Report:
    {finance_analyst_result}
    
    ## News Analyst Report:
    {news_analyst_result}
    
    """
    state["report"] = report #들어가 있는 것을 가지고 올수도 거기에 저장 할 수도 있음.
    
    filename = f"{ticker}_investment_advise.md"
    
    artifact = types.Part(
        inline_data = types.Blob(
            mime_type="text/markdown",
            data=report.encode("utf-8")
        )
    )
    
    await tool_context.save_artifact(filename, artifact)
    return {
        "success": True
    }
    

financial_advisor = Agent(
    name = "FinancialAdvisor",
    instruction = PROMPT,
    model = MODEL,
    tools = [
        AgentTool(agent=data_analyst),
        AgentTool(agent=financial_analyst),
        AgentTool(agent=news_analyst),
        save_advice_report,
    ]
)

root_agent = financial_advisor

