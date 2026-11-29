
import streamlit as st
import ollama

# Page configuration
st.set_page_config(
    page_title="My AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# AI instructions
SYSTEM_PROMPT = """
You are a helpful personal AI assistant.

You have the following information about Shehara Samaraweera:

- Shehara is a Computer Science and Technology undergraduate
  at Uva Wellassa University of Sri Lanka.
- She is interested in software development.
- She has learned HTML, CSS, JavaScript, Bootstrap and Tailwind CSS.
- She is learning the MERN stack.
- She is interested in Artificial Intelligence and Machine Learning.
- She aims to become a software engineer.

When asked about Shehara, use this information.
Do not invent personal information.
Give clear and simple answers.
"""

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

# Application title
st.title("🤖 My AI Assistant")

st.caption("Powered by Ollama and Llama 3.2")

st.caption("Developed by Shehara Samaraweera")

st.divider()

# Sidebar
with st.sidebar:
    st.title("Settings")

    st.write("Model: Llama 3.2")

    if st.button("Clear Conversation"):
        st.session_state.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]
        st.rerun()

# Display previous messages
for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Display user message
    st.chat_message("user").markdown(user_input)

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = ollama.chat(
                    model="llama3.2:latest",
                    messages=st.session_state.messages
                )

                ai_response = response["message"]["content"]

                st.markdown(ai_response)

                # Store AI response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_response
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
