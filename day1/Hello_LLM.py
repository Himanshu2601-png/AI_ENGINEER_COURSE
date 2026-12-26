import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
My_API_KEY = os.getenv("GROQ_API_KEY")




if not My_API_KEY :
    raise ValueError("API ERROR")

client = Groq(api_key=My_API_KEY)
model = "openai/gpt-oss-20b"
role = "user"
prompt = "Do You Know Himanshu Solanki who craked Gate Exam and Doing LeetCode ?"

message = {
    "role" : role ,
    "content" : prompt
    
}

messages =[message]
resoponse = client.chat.completions.create(model = model , messages = messages)

print(resoponse.choices[0].message.content)

