import os
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.outchain import ollamaLLM

#prompt template
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. please respond
         to the question asked"),
         ("user, "Question:{question}")"
         
    ]
)
#streamlit template
st.title("MY CHATBOT.py")
input text-st.text_input("Ask your question?")
#Ollama model
llm = OllamaLLM(model-"gemma2:2b")
output parser-StrOutputParser()
chain=prompt |llm|output parser
st.written(chain.invote({"question":input text}))
