import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY is not set")
client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"
role="user"
prompt="suggest me a name for my food company"
message={
    "role": role,
    "content": prompt,
}
message_system={
    "role": "system",
    "content": "you are my brand manager, who suggests name for my food company, name should be in one word, suggest only one."
    
}
messages=[message_system, message]

response=client.chat.completions.create(model=model, messages=messages, temperature=1)
#print(response)
print("#####################################")

answer=response.choices[0].message.content
print(answer)
