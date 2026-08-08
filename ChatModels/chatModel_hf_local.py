#Do not run this file because it will download and run locally
from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFacePipeline.from_model_id(
    model_id="deepseek-ai/DeepSeek-R1-0528",
        pipeline_kwargs=dict(
                            max_new_tokens=256,
                            temperature=0.2,       
                            )
)

model=ChatHuggingFace(llm=llm)
print(model.content)


