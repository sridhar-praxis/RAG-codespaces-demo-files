# chatbot.py - a simple chatbot that remembers the conversation
from groq import Groq

client = Groq()      # finds GROQ_API_KEY by itself

# The conversation so far. It starts with the rules.
history = [
    {"role": "system", "content": "You are a friendly assistant. Reply in one or two short sentences of plain text."}
]


def reply(message):
    """Send the user's message to Groq and return the answer."""
    history.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=history,            # the whole conversation, oldest first
        max_tokens=600,
        reasoning_effort="low",
    )
    answer = response.choices[0].message.content

    history.append({"role": "assistant", "content": answer})     # remember the answer too
    return answer
