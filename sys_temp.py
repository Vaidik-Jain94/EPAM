import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq 

load_dotenv()
my_api_key = os.getenv("groq_API_key")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client = Groq(api_key=my_api_key)

# SYSTEM ROLE

# model = "openai/gpt-oss-20b"
# role = "user"
# prompt = "i love u baby"

# message_system = {
#     "role": "system",
#     "content": "you are my loving girlfriend"
# }

# message_system = {
#     "role": "system",
#     "content": "you are my colleague and also my manager"
# }

# message = {
#     "role": role,
#     "content": prompt
# }

# messages = [message_system, message]

# response = client.chat.completions.create(model=model, messages=messages)
# print(response)

# TEMPERATURE

model = "openai/gpt-oss-20b"
role = "user"
prompt = "suggest me a name for my food company"

message_system = {
    "role": "system",
    "content": "you are a brand manager who suggests me name for my food company in one word"
}

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages, temperature=2)
# print(response)

print("##################################")

answer = response.choices[0].message.content
print(answer)