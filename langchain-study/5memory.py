from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

agent = create_agent(
    "deepseek-chat",
    checkpointer = InMemorySaver()
)

config = {"configurable": {"thread_id": "thread_1"}}

agent.invoke(
    {"messages": [HumanMessage("你好，我是zzy，我喜欢猫猫。")]},
    config
)

response = agent.invoke(
    {"messages": [HumanMessage("你好，我是谁？我喜欢什么？")]},
    config
)

print(response)







import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

connection = sqlite3.connect("resources/checkpoint.db", check_same_thread=False)
checkpointer = SqliteSaver(connection)
checkpointer.setup()

agent = create_agent(
    "deepseek-chat",
    checkpointer = checkpointer
)

config1 = {"configurable": {"thread_id": "thread_2"}}
agent.invoke(
    {"messages": [HumanMessage("你好，我是ZhangZhiyuan，我喜欢狗狗。")]},
    config1
)

response1 = agent.invoke(
    {"messages": [HumanMessage("你好，我是谁？我喜欢什么？")]},
    config1
)
print(response1)






# 记忆管理 ———— 摘要
from langchain.agents.middleware import SummarizationMiddleware
from langchain_core.runnables import RunnableConfig

checkpointer = InMemorySaver()

middleware = SummarizationMiddleware(
    model = "deepseek-chat",
    trigger = ("messages", 3),
    keep = ("messages", 1),
)

agent = create_agent(
    "deepseek-chat",
    checkpointer = checkpointer,
    middleware = [middleware]
)

config: RunnableConfig = {"configurable": {"thread_id": "thread_3"}}
agent.invoke({"messages": [HumanMessage(content = "你好，我是Zhangzy")]}, config)
agent.invoke({"messages": [HumanMessage(content = "我喜欢的动物是小兔子")]}, config)
agent.invoke({"messages": [HumanMessage(content = "我喜欢的运动是羽毛球")]}, config)

final_response = agent.invoke({"messages": [HumanMessage(content = "你还记得我吗？")]}, config)

print(final_response)
# {
#   "messages": [
#     {
#       "content": "Here is a summary of the conversation to date:\n\n## SESSION INTENT\n用户Zhangzy（张老师）正在逐步分享个人兴趣爱好，尚未提出具体任务或目标。当前已知爱好：小兔子、羽毛球。\n\n## SUMMARY\n- 用户为中文用户，姓名Zhangzy，可称呼为“张老师”。\n- 已确认两个爱好：喜欢小兔子、喜欢打羽毛球。\n- AI已回应并围绕两个爱好提供多个可能的交流方向（兔子品种/习性/故事/绘画，羽毛球技术/装备/赛事/与兔子结合），等待用户进一步引导。\n\n## ARTIFACTS\nNone\n\n## NEXT STEPS\n等待用户提出具体问题、需求或任务，或选择AI建议的某个方向深入交流，以进入实质性协助阶段。",
#       "additional_kwargs": {
#         "lc_source": "summarization"
#       },
#       "response_metadata": {},
#       "id": "2453e522-0f68-4d41-8e85-31841b894bb1"
#     },
#     {
#       "content": "你还记得我吗？",
#       "additional_kwargs": {},
#       "response_metadata": {},
#       "id": "ee033803-c720-4cc3-89b0-19519d1b58ac"
#     },
#     {
#       "content": "张老师，您好！当然记得您。您之前提到喜欢小兔子和打羽毛球，我们正围绕这两个爱好展开了不少有趣的交流方向，比如兔子品种、羽毛球技术，甚至把它们结合起来聊。您今天想接着聊哪个方向？或者有新的兴趣想分享吗？我随时可以陪您深入聊下去~ 🐇🏸",
#       "additional_kwargs": {
#         "refusal": null
#       },
#       "response_metadata": {
#         "token_usage": {
#           "completion_tokens": 72,
#           "prompt_tokens": 167,
#           "total_tokens": 239,
#           "completion_tokens_details": null,
#           "prompt_tokens_details": {
#             "audio_tokens": null,
#             "cached_tokens": 0
#           },
#           "prompt_cache_hit_tokens": 0,
#           "prompt_cache_miss_tokens": 167
#         },
#         "model_provider": "deepseek",
#         "model_name": "deepseek-v4-flash",
#         "system_fingerprint": "fp_8b330d02d0_prod0820_fp8_kvcache_20260402",
#         "id": "f7237257-0977-4166-af2a-807d7a9803d6",
#         "finish_reason": "stop",
#         "logprobs": null
#       },
#       "id": "lc_run--019e2fea-bbec-7d10-8233-b83101ec9137-0",
#       "tool_calls": [],
#       "invalid_tool_calls": [],
#       "usage_metadata": {
#         "input_tokens": 167,
#         "output_tokens": 72,
#         "total_tokens": 239,
#         "input_token_details": {
#           "cache_read": 0
#         },
#         "output_token_details": {}
#       }
#     }
#   ]
# }




