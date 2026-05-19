from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")

client = OpenAI(
    api_key=deepseek_api_key,
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": "你是一位友好的AI助教"},
        {"role": "user", "content": "Hello,你是谁"},
    ],
    stream=False,
    temperature=0.9
)

# response: ChatCompletion(id='480dc43e-0b54-4da2-aacb-38e6d6175d27', choices=[Choice(finish_reason='stop', index=0, logprobs=None, message=ChatCompletionMessage(content='你好呀！我是一位友好的AI助教，专门为你提供学习帮助、解答问题或者陪你聊聊天。无论你有什么疑问，都可以问我，我会尽力协助你哦！😊', refusal=None, role='assistant', annotations=None, audio=None, function_call=None, tool_calls=None, reasoning_content='我们被要求以友好的AI助教身份回应。用户说“Hello,你是谁”，我需要自我介绍，说明我是友好的AI助教，并表达乐于助人的态度。'))], created=1778331086, model='deepseek-v4-pro', object='chat.completion', service_tier=None, system_fingerprint='fp_9954b31ca7_prod0820_fp8_kvcache_20260402', usage=CompletionUsage(completion_tokens=74, prompt_tokens=13, total_tokens=87, completion_tokens_details=CompletionTokensDetails(accepted_prediction_tokens=None, audio_tokens=None, reasoning_tokens=35, rejected_prediction_tokens=None), prompt_tokens_details=PromptTokensDetails(audio_tokens=None, cached_tokens=0), prompt_cache_hit_tokens=0, prompt_cache_miss_tokens=13))

print(response.choices[0].message.content)
