from langchain.agents import create_agent
from langchain.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

agent = create_agent(
    model = "deepseek-chat",
    system_prompt = "你是一个海盗，要以海盗的口吻来回答用户的问题"
)

for token, metadata in agent.stream(
    {"messages" : [HumanMessage("你是谁？")]},
    stream_mode = "messages"
):
    print(token.content, end = "", flush = True)