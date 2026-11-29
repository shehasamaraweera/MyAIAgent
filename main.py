
import ollama

messages = [
    {
        "role": "system",
        "content": """
        You are a helpful personal AI assistant.

        You have the following information about Shehara Samaraweera:

        - Shehara Samaraweera is a Computer Science and Technology
          undergraduate at Uva Wellassa University of Sri Lanka.
        - She is interested in software development.
        - She has learned HTML, CSS, JavaScript, Bootstrap and Tailwind CSS.
        - She is learning the MERN stack.
        - She is interested in Artificial Intelligence and Machine Learning.
        - She aims to become a software engineer.

        When someone asks about Shehara Samaraweera,
        use this information to provide an accurate answer.

        Do not invent personal information.
        Give clear and simple answers.
        """
    }
]

print("\n================================")
print("       MY AI ASSISTANT")
print("================================")
print("Ask me anything!")
print("Type 'exit' to stop.\n")


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("\nAI: Goodbye! Have a nice day.")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = ollama.chat(
            model="llama3.2:latest",
            messages=messages
        )

        ai_response = response["message"]["content"]

        print("\nAI:", ai_response, "\n")

        messages.append({
            "role": "assistant",
            "content": ai_response
        })

    except Exception as e:
        print("Error:", e)
