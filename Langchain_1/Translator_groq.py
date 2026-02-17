import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
load_dotenv()

open_api_key=os.getenv("OPENAI_API_KEY")
groq_api_key=os.getenv("GROQ_API_KEY")



model=ChatGroq(model="openai/gpt-oss-120b",groq_api_key=groq_api_key)
prompt=ChatPromptTemplate.from_messages([
    ("system","Translate given text from English to {language}"),
    ("user","Text: {text}")
])
parser=StrOutputParser()
chain=prompt|model|parser


st.title("Translator")
languages = ["English", "Hindi", "Spanish", "French", "German", "Chinese", "Japanese"]

input_text=st.text_input("Enter text to translate from English to your selected language")
selected_lang = st.selectbox("Select target language:", languages)
if input_text and selected_lang:
    st.write(chain.invoke({"language":selected_lang,"text":input_text}))