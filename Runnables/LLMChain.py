from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Create the LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Create prompt
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Suggest a catchy blog title about {topic}"
)

# Create Runnable chain
chain = prompt | llm

# Take input
topic = input("Enter a topic: ")

# Run chain
response = chain.invoke({
    "topic": topic
})

print("Generated Blog Title:", response.content)