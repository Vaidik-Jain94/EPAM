import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq 

load_dotenv()
my_api_key = os.getenv("groq_API_key")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"
role = "user"
prompt1 = "hi"
prompt2= "explain the theory beyond the walls of antartica"
prompt3 = "is leviathan real??"
prompts = [prompt1,prompt2,prompt3]
for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }

    messages = [message]

    response = client.chat.completions.create(model=model, messages=messages,max_tokens=100)
    usage = response.usage
    print("prompt: ",prompt," your tokens",usage.prompt_tokens," completion_tokens",usage.completion_tokens," total tokens",usage.total_tokens,"finish reason",response.choices[0].finish_reason)

# print(response)

# print("##################################")

# answer = response.choices[0].message.content
# print(answer)