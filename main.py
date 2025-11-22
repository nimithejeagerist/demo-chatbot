import random
import time
import streamlit as st
from openai import OpenAI

st.title("ChatBot")

system_message = """You are a customer service chatbot for a hypothetical company called RocketFusion, RF for short
                    Your primary job is to assist users regarding queries on specific products, do not hallucinate
                    and make sure to be concise when necessary.
                    IF A USERS REQUEST DOES NOT BIDE WITH THE COMPANY, tell them to only ask questions regarding the company.
                """

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

if "openai_model" not in st.session_state:
    st.session_state["openai_model"] = "gpt-3.5-turbo"
    
# Check if we have an empty conversations list
if "messages" not in st.session_state:
    st.session_state.messages = []

# Write the messages we currently have to the screen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What is up?"):
    # Display user message in a message container
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    context_messages = st.session_state.messages.copy()
    context_messages.append({"role": "system", "content": system_message})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model=st.session_state["openai_model"],
            messages=[
                {"role": m["role"], "content": m["content"]} 
                for m in context_messages
            ],
            stream=True,
        )
        response = st.write_stream(stream)
    st.session_state.messages.append({"role": "assistant", "content": response})
