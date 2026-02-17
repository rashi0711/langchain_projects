from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import os
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
from dotenv import load_dotenv
load_dotenv()
groq_api_key=os.getenv("GROQ_API_KEY")
model=ChatGroq(model="openai/gpt-oss-120b",groq_api_key=groq_api_key)
prompt=ChatPromptTemplate.from_messages([
    ("system","Translate given text from English to {language}"),
    ("user","Text: {text}")
])
strparser=StrOutputParser()
chain=prompt|model|strparser

#App definition
app=FastAPI(title="Langserve API",version="1.0.0",description="Making api for langserve application")

#add routes
add_routes(app,chain,path="/chain")

#to run fastapi
if __name__== "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)
