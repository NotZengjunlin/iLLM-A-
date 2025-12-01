
# Option 1: Query the in-house LLM (qwen2.5:32b)
import requests
import os

class LLM:
    def __init__(self, sysprompt, example, temperature=0.1):
        self.id = 0
        self.temperature = temperature  # 新增: 添加temperature参数存储
        self.chat_history = [
            {"role": "system", "content": sysprompt}
        ]
        if example:
            self.prompt = sysprompt + f'\nFollow these examples delimited with “”" as a guide.\n'
            keys = list(example.keys())
            for key in keys:
                input = example[key]
                index = input.find("\n") + 1
                self.prompt += f'“”"\nUser: {input[:index - 1]}\nAssistant: {input[index:]}“”"\n'
                self.chat_history.append({"role": "user", "content": input[:index - 1]})
                self.chat_history.append({"role": "assistant", "content": input[index:]})
        else:
            self.prompt = sysprompt

    def ask(self, prompt, stop=["\n"], max_tokens=5000):
        url = "LLM_ENDPOINT"
        headers = {"Authorization": "Bearer sk-ollama-LLM_API_TOKEN"}# Bearer Token

        data = {
            "model": "qwen2.5:32b",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "temperature": self.temperature,
            "stream": False
        }
        try:
            response = requests.post(url, json=data, headers=headers)
            response.raise_for_status()
            result = response.json()
            if "choices" in result and len(result["choices"]) > 0:
                return result["choices"][0]["message"]["content"]
            return ""
        except Exception as e:
            print(f"Request failed: {e}")
            return ""


# # Option 2: Query the planning API for online inference
# import os
# from openai import OpenAI
#
# class LLM:
#     def __init__(self, sysprompt, example, temperature=0.5):
#         self.temperature = temperature
#         self.chat_history = [
#             {"role": "system", "content": sysprompt}
#         ]
#
#         self.prompt = sysprompt
#         self.client = OpenAI(
#             api_key="API_KEY", # Replace with your API_KEY
#             base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
#         )
#
#     def ask(self, prompt, stop=["\n"], max_tokens=1000):
#
#         try:
#             response = self.client.chat.completions.create(
#                 # model="qwen2.5-32b-instruct",qwen2.5-vl-72b-instruct,deepseek-v3，qwen-plus-latest，qwen3-32b
#                 model ="qwen-turbo-latest",
#                 messages=[{"role": "user", "content": prompt}],
#                 max_tokens=max_tokens,
#                 temperature=self.temperature,
#                 stream=False,
#                 extra_body={"enable_thinking": False}
#             )
#             return response.choices[0].message.content
#         except Exception as e:
#             print(f"Request failed: {e}")
#             return ""