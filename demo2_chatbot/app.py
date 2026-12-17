# app.py - puts the chatbot behind a URL
from fastapi import FastAPI
from fastapi.responses import FileResponse

from chatbot import reply      # our own file, chatbot.py

app = FastAPI()


@app.get("/")
def home():
    """Show the web page."""
    return FileResponse("index.html")


@app.get("/chat")
def chat(message: str):
    """Answer one message and send the answer back."""
    return {"answer": reply(message)}
