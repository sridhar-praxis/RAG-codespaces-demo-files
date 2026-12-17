# app.py - puts the BlueKite assistant behind a URL
from fastapi import FastAPI
from fastapi.responses import FileResponse

from bluekite import reply      # the ONLY line of code that changed

app = FastAPI()


@app.get("/")
def home():
    """Show the web page."""
    return FileResponse("index.html")


@app.get("/chat")
def chat(message: str):
    """Answer one message and send the answer back."""
    return {"answer": reply(message)}
