# check_keys.py - checks that both API keys work
import os

from google import genai
from groq import Groq


def check_groq():
    """Ask Groq for its list of models. This works only with a good key."""
    client = Groq()
    client.models.list()


def check_gemini():
    """Ask Gemini to embed one word. This works only with a good key."""
    client = genai.Client()
    client.models.embed_content(model="gemini-embedding-001", contents="hello")


def check(name, function):
    """Run one check and print the result."""
    if not os.environ.get(name):
        print("❌", name, "was not found")
        return
    try:
        function()
        print("✅", name, "works")
    except Exception as error:
        print("❌", name, "was found, but it did not work:", str(error)[:150])


check("GROQ_API_KEY", check_groq)
check("GEMINI_API_KEY", check_gemini)
