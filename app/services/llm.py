import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    groq_api_key= os.getenv("GROQ_API"), 
    model_name="llama-3.1-8b-instant", 
    streaming=True
)

def call_llm(prompt: str):
    final_txt = ""

    for chunk in llm.stream(prompt):
        token = chunk.content
        print(token, end='', flush=True)
        final_txt += token
    
    print()
    return final_txt



    # res = llm.invoke(prompt)

    # for chunk in llm.astream(prompt):
    #     yield chunk.content
    # return res.content