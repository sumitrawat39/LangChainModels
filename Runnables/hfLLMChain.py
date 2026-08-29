from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-4-31B-it",
    task="text-generation",
    temperature=0.7,
    max_new_tokens=100,
)

chat_model = ChatHuggingFace(llm=llm)

prompt = ChatPromptTemplate.from_messages([
    ("human", "Suggest a catchy blog title about {topic}")
])

parser = StrOutputParser()

chain = prompt | chat_model | parser

topic = input("Enter a topic: ")

output = chain.invoke({"topic": topic})

print("Generated Blog Title:", output)