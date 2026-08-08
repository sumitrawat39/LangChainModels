from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4',temperature=0,max_completion_tokens=10)
#0.0-0.3 More deterministic
#0.7-1.5 More random


result=model.invoke("What is the capuital of india?")
print(result.content)