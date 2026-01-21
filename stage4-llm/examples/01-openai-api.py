"""
OpenAI API使用示例
展示如何调用OpenAI API
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 初始化客户端
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def simple_completion():
    """简单的文本补全"""
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is Python?"}
        ],
        temperature=0.7,
        max_tokens=150
    )
    
    return response.choices[0].message.content


def streaming_completion():
    """流式响应"""
    stream = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "Tell me a short story about Python."}
        ],
        stream=True
    )
    
    print("Streaming response:")
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


def function_calling_example():
    """函数调用示例"""
    # 定义函数
    functions = [
        {
            "name": "get_weather",
            "description": "Get the current weather in a location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"]
                    }
                },
                "required": ["location"]
            }
        }
    ]
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "What's the weather in Beijing?"}
        ],
        functions=functions,
        function_call="auto"
    )
    
    message = response.choices[0].message
    
    if message.function_call:
        print(f"Function: {message.function_call.name}")
        print(f"Arguments: {message.function_call.arguments}")
    
    return message


def prompt_engineering_examples():
    """Prompt工程示例"""
    
    # 1. Zero-shot prompting
    zero_shot_prompt = "Translate the following English text to French: Hello, how are you?"
    
    # 2. Few-shot prompting
    few_shot_prompt = """
    Translate English to French:
    
    English: Hello
    French: Bonjour
    
    English: Goodbye
    French: Au revoir
    
    English: Thank you
    French: """
    
    # 3. Chain-of-Thought
    cot_prompt = """
    Solve the following problem step by step:
    
    Problem: A store has 15 apples. They sell 6 apples and then receive 10 more. How many apples do they have now?
    
    Solution:
    1. Start with 15 apples
    2. Sell 6 apples: 15 - 6 = 9 apples
    3. Receive 10 more: 9 + 10 = 19 apples
    Answer: 19 apples
    """
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": cot_prompt}
        ]
    )
    
    return response.choices[0].message.content


if __name__ == "__main__":
    # 注意：需要设置OPENAI_API_KEY环境变量
    print("OpenAI API示例")
    print("=" * 50)
    
    # 如果API密钥未设置，跳过实际调用
    if not os.getenv("OPENAI_API_KEY"):
        print("请设置OPENAI_API_KEY环境变量")
        print("可以创建.env文件并添加：OPENAI_API_KEY=your_key_here")
    else:
        # 取消注释以运行示例
        # result = simple_completion()
        # print(f"Simple completion: {result}")
        
        # streaming_completion()
        
        print("\n提示：取消注释代码以运行示例")

