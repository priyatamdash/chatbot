import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

# Load env
load_dotenv()

# Initialize model
model = ChatMistralAI(
    model="mistral-small-2603",
    temperature=0.9,
    max_tokens=30
)

st.title("AI Chatbot 🤖")

# Mode selection
mode_option = st.selectbox(
    "Choose your AI mode",
    ["Angry", "Funny", "Sad"]
)

# Set mode
if mode_option == "Angry":
    mode = "You are an angry AI agent. You respond aggressively and impatiently."
elif mode_option == "Funny":
    mode = "You are a very funny AI agent. You respond with humor and jokes."
elif mode_option == "Sad":
    mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."

# Initialize chat
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=mode)]

# Reset system message if mode changes
if st.session_state.messages[0].content != mode:
    st.session_state.messages = [SystemMessage(content=mode)]

# User input
user_input = st.text_input("You:")

if user_input:
    if user_input == "0":
        st.stop()

    st.session_state.messages.append(HumanMessage(content=user_input))

    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(AIMessage(content=response.content))

# Display chat
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.write(f"You: {msg.content}")
    elif isinstance(msg, AIMessage):
        st.write(f"Bot: {msg.content}")