import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    message = {
        "role": "user",
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages)
    ans = response.choices[0].message.content
    return ans

# bad_prompt = """
# this is a user complaint:
# my laptop is not working 
# classify this
# """
# print(llm_ans(bad_prompt))

# bad_prompt = """
# #Role:
# you are a support assistant at a mobile/laptop company
# this is a user complaint:
# my laptop is not working 
# classify this
# """
# print(llm_ans(bad_prompt))

# bad_prompt = """
# #Role:
# you are a support assistant at a mobile/laptop company
# #Task:
# you have to classify the issue in a category
# this is a user complaint:
# my laptop is not working 
# """
# print(llm_ans(bad_prompt))

# bad_prompt = """
# #Role:
# you are a support assistant at a mobile/laptop company
# #Task:
# you have to classify the issue in a category
# #constraint:
# you have to classify the issue in one of the three categories namely billing,technical,return
# this is a user complaint:
# my laptop is not working 
# """
# print(llm_ans(bad_prompt))

# bad_prompt = """
# #Role:
# you are a support assistant at a mobile/laptop company
# #Task:
# you have to classify the issue in a category
# #constraint:
# you have to classify the issue in one of the three categories namely billing,technical,return
# #output format:
# your answer should be in one word only, the one word should be one of the categories given in constraints
# this is a user complaint:
# my laptop is not working 
# """
# print(llm_ans(bad_prompt))

bad_prompt = """
#Role:
you are a support assistant at a mobile/laptop company
#Task:
you have to classify the issue in a category
#constraint:
you have to classify the issue in one of the three categories namely billing,technical,return
#output format:
your answer should be in one word only, the one word should be one of the categories given in constraints
#example:
for instance if a user complain says he wants a refund then the category is return
#fallback:
if the issue is unrelated to any of the categories mentioned in constraints then the answer should be other
this is a user complaint:
my gf left me
"""
print(llm_ans(bad_prompt))