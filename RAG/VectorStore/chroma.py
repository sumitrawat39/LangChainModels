from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

# 1. Create embedding model
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# 2. Create Chroma vector store
vector_store = Chroma(
    collection_name="my_documents",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# 3. Documents you want to store
documents = [
    "RAG stands for Retrieval Augmented Generation.",
    "LangChain is a framework for building applications using LLMs.",
    "Chroma is a vector database used to store and search embeddings."
]

# 4. Store documents
vector_store.add_texts(documents)

print("Documents and embeddings stored successfully!")