# app.py - puts the RAG pipeline behind a URL
from fastapi import FastAPI
from fastapi.responses import FileResponse

from rag import ask      # our own file, rag.py

app = FastAPI()


@app.get("/")
def home():
    """Show the web page."""
    return FileResponse("index.html")


@app.get("/ask")
def ask_question(question: str):
    """Answer one question and send the answer back."""
    return {"answer": ask(question)}
