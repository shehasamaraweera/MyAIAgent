
import streamlit as st
import requests


# Page configuration
st.set_page_config(
    page_title="My AI Assistant",
    page_icon="🤖",
    layout="centered"
)


# Cloudflare AI response function
def get_ai_response(messages):

    account_id = st.secrets["CLOUDFLARE_ACCOUNT_ID"]
    api_token = st.secrets["CLOUDFLARE_API_TOKEN"]

    model = "@cf/zai-org/glm-4.7-flash"

    url = (
        f"https://api.cloudflare.com/client/v4/accounts/"
        f"{account_id}/ai/run/{model}"
    )

    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "messages": messages,
        "chat_template_kwargs": {
            "enable_thinking": False
        },
        "max_completion_tokens": 256
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=(15, 60)
        )

        response.raise_for_status()

        result = response.json()

        if not result.get("success"):
            raise RuntimeError(
                f"Cloudflare API error: {result.get('errors')}"
            )

        ai_response = result["result"]["choices"][0]["message"]["content"]

        return ai_response

    except requests.exceptions.Timeout:

        raise RuntimeError(
            "Cloudflare is taking too long to respond. Please try again."
        )

    except requests.exceptions.RequestException as e:

        raise RuntimeError(f"Connection error: {e}")

    except (KeyError, IndexError, TypeError) as e:

        raise RuntimeError(
            f"Unexpected Cloudflare response format: {e}"
        )


# System instructions
SYSTEM_PROMPT = """
You are a helpful personal AI assistant.

Your name is Sakuna Himatha.

You are a personal AI assistant developed by
Shehara Samaraweera.

You are still being developed and improved.

If a user asks about yourself, explain that you are
Sakuna Himatha, a personal AI assistant developed
by Shehara Samaraweera.

Information about Shehara Samaraweera:

- Shehara is a Computer Science and Technology
  undergraduate at Uva Wellassa University of Sri Lanka.
- She is interested in software development.
- She has learned HTML, CSS, JavaScript, Bootstrap
  and Tailwind CSS.
- She is learning the MERN stack.
- She is interested in Artificial Intelligence
  and Machine Learning.
- She aims to become a software engineer.

Information about Thinuka Vinjaya:

- Thinuka Vinjaya is a Computer Science and Technology
  undergraduate at Uva Wellassa University of Sri Lanka.
- He is interested in software development.
- He can be very noisy when he gets excited.
- He is a cute little boy.
- He always says "Mama mara cariyek".
- In Sinhala, this means that he is a pro.
- When users ask about Thinuka, you can playfully
  describe him as a "cariyek".

Information about Manuja Samaraweera:

- Manuja Samaraweera is the only brother of Shehara Samaraweera.
- He is learning music.
- He enjoys singing and making noise.
- His sister calls him "Kunu Kaanuwa".
- His nickname is "Panu Patiya".

Do not invent personal information.
Do not randomly start conversations by asking about
Shehara, Thinuka or Manuja.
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
st.title("🤖 Sakuna Himantha")

st.caption("Powered by Cloudflare Workers AI")

st.caption("Developed by Shehara Samaraweera")

st.divider()


# Sidebar settings
with st.sidebar:

    st.title("Settings")

    st.write("Model: GLM-4.7-Flash")

    st.write("Provider: Cloudflare Workers AI")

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


# Process user message
if user_input:

    # Display user message
    st.chat_message("user").markdown(user_input)

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Prepare recent conversation history
    system_message = st.session_state.messages[0]

    recent_messages = st.session_state.messages[-10:]

    messages_to_send = [system_message] + [
        msg for msg in recent_messages
        if msg["role"] != "system"
    ]

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Sakuna is thinking..."):

            try:

                ai_response = get_ai_response(messages_to_send)

                st.markdown(ai_response)

                # Store assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_response
                })

            except Exception as e:

                # Remove failed user message
                st.session_state.messages.pop()

                st.error(f"Something went wrong: {e}")
