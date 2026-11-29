
import streamlit as st
import requests


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="My AI Assistant",
    page_icon="🤖",
    layout="centered"
)


# =====================================
# AI RESPONSE FUNCTION
# =====================================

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
        "max_completion_tokens": 256,
        "chat_template_kwargs": {
            "enable_thinking": False
        }
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=(15, 180)
        )

        response.raise_for_status()

        result = response.json()

        if not result.get("success"):
            raise RuntimeError(
                f"Cloudflare API error: {result.get('errors')}"
            )

        ai_response = (
            result["result"]["choices"][0]["message"]["content"]
        )

        return ai_response

    except requests.exceptions.Timeout:

        raise RuntimeError(
            "Cloudflare is taking too long to respond. "
            "Please try again later."
        )

    except requests.exceptions.RequestException as e:

        raise RuntimeError(
            f"Cloudflare connection error: {e}"
        )

    except (KeyError, IndexError, TypeError) as e:

        raise RuntimeError(
            f"Unexpected Cloudflare response format: {e}"
        )


# =====================================
# SYSTEM PROMPT
# =====================================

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


# =====================================
# INITIALIZE CHAT HISTORY
# =====================================

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]


# =====================================
# APPLICATION HEADER
# =====================================

st.title("🤖 Sakuna Himantha")

st.caption("Powered by Cloudflare Workers AI")

st.caption("Developed by Shehara Samaraweera")

st.divider()


# =====================================
# SIDEBAR
# =====================================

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


# =====================================
# DISPLAY CHAT HISTORY
# =====================================

for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# =====================================
# CHAT INPUT
# =====================================

user_input = st.chat_input("Ask me anything...")


# =====================================
# PROCESS USER MESSAGE
# =====================================

if user_input:

    # Display user message
    st.chat_message("user").markdown(user_input)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Keep system prompt and recent messages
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

                # Save AI response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_response
                })

            except Exception as e:

                st.session_state.messages.pop()

                st.error(f"Something went wrong: {e}")
