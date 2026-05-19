from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()


# @tool("square_root", description = "Calculate the square root of a number")
# def tool1(x : float) -> float:
#     return x ** 0.5
@tool
def square_root(x: float) -> float:
    """Calculate the square root of a number"""
    return x ** 0.5

search_tool = TavilySearch(
    max_result = 5,
    topic = "general"
)

# result = search_tool.invoke("蓝瘦香菇是什么梗？")
# print(result)

agent = create_agent(
    model = "deepseek-chat",
    tools = [search_tool],
    system_prompt = "你是一个智能助手，使用工具来解决用户问题"
)

response = agent.invoke(
    {"messages" :[HumanMessage(content = "蒸蚌是什么梗？")]},
)

for message in response["messages"]:
    message.pretty_print()

