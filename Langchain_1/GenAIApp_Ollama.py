import os
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
from dotenv import load_dotenv
load_dotenv()

os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"]=os.getenv("LANGCHAIN_PROJECT")
os.environ["LANGCHAIN_TRACING"]="true"

prompt=ChatPromptTemplate.from_messages([
    ("system","Please answer questions based on context provided"),
    ("user","Question: {question}")
])




st.title("LangChain Application using Embedding_Gemma Model")
input_text=st.text_input("What is on your mind?")

print(input_text)
llm=Ollama(model="qwen3")
strparser=StrOutputParser()
chain=prompt|llm|strparser

print(chain)
if input_text:
    st.write(chain.invoke({"question":input_text}))