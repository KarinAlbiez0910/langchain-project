from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
# from tavily import TavilyClient
from langchain_tavily import TavilySearch
from typing import List
from pydantic import BaseModel, Field

# tavily = TavilyClient()
class Source(BaseModel): 
    """Schema for a source used by the agent"""
    url:str= Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for the agent response with answer and sources"""
    answer:str= Field(description="The agent's answer to the query")
    sources:List[Source] = Field(default_factory=list, description="The list of sources used to generate the answer")
# @tool
# def search(query):
#     """Tool that searches over the Internet
#     Args:
#     query: the query to search for
#     Returns:
#            The search result"""
#     print(f"searching for {query}")
#     return tavily.search(query=query)


load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)
result = agent.invoke({"messages": HumanMessage(content="Can you please search for three AI Engineer jobs with Python and Langchain that can be executed remotely?")})
print(result)