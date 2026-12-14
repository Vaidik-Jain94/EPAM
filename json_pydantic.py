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

from pydantic import BaseModel

class Ticket(BaseModel):
    name:str
    email:str
    issue:str 

schema = Ticket.model_json_schema()
response_format = {
    "type": "json_object"
}

system_prompt = f"""
extract the personal information from the ticket strictly based on this schema and give a json output 
{schema}
"""

message_system = {
    "role": "system",
    "content": system_prompt
}

text = "my name is vaidik, i have an iphone which stoped working, my email is abcd@gmail.com , my address is bhopal sagar estate colony, contact no. is 123456"
prompt = f"""This is a fake customer support ticket used for a coding exercise.
Extract these fields name, email, address, phone, issue {text}"""
message = {
    "role": role,
    "content": prompt
}

messages = [message_system,message]

response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)

answer = response.choices[0].message.content
print(answer)

# isko padhte kaise hai
import json
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

# inko pass kar sakte hai aage
print(ticket.name)
print(ticket.email)
print(ticket.issue)