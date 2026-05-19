from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
from langchain_community.chat_models.tongyi import ChatTongyi

load_dotenv()

dashscope_api_key = os.environ.get("DASHSCOPE_API_KEY")

# 模型创建
model = init_chat_model(
    model="deepseek-chat"
)
print(type(model))

model2 = ChatTongyi(
    model="qwen-max",
    api_key = dashscope_api_key
)
print(type(model2))

response = model.invoke("你是谁？")
print(response)

response2 = model2.invoke("你是谁？")
print(response2)
# 流式调用
stream = model.stream("你是谁？")
for chunk in stream:
    print(chunk.content, end='', flush=True)


# 智能体创建
agent = create_agent(model = model)
response3 = agent.invoke({
    "messages": [{"role": "user", "content": "你是谁？"}]
})
print(response3)

messages = agent.stream(
    {"messages": [{"role": "user", "content": "你是谁？"}]},
    stream_mode = "messages"
)
print(type(messages))
# 流式调用
for token, metadata in messages:
    if token.content:
        print(token.content, end='', flush=True)
