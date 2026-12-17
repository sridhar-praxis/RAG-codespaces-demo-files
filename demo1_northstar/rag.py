# rag.py - the RAG pipeline from Module 3, in one file
from urllib.request import urlretrieve

import chromadb
from google import genai
from groq import Groq
from pypdf import PdfReader

PDF_URL = "https://raw.githubusercontent.com/sridhar-praxis/pdfs-for-RAG-demos/main/Northstar%20Electric%20Mobility.pdf"

RULES = """Answer the question using ONLY the context you are given.
End with the page number, like (page 2).
If the answer is not in the context, reply only with: I could not find that in the document."""

groq_client = Groq()              # finds GROQ_API_KEY by itself
gemini_client = genai.Client()    # finds GEMINI_API_KEY by itself
collection = chromadb.Client().get_or_create_collection("northstar")


def embed(texts):
    """Turn a list of texts into a list of embeddings."""
    response = gemini_client.models.embed_content(model="gemini-embedding-001", contents=texts)
    vectors = []
    for item in response.embeddings:
        vectors.append(item.values)
    return vectors


def prepare():
    """Load the PDF, chunk it, embed the chunks and store them in Chroma."""
    urlretrieve(PDF_URL, "northstar.pdf")      # download the PDF from GitHub
    chunks = []
    ids = []
    page_number = 1
    for page in PdfReader("northstar.pdf").pages:
        words = page.extract_text().split()
        for start in range(0, len(words), 90):              # a new chunk every 90 words
            text = " ".join(words[start:start + 120])       # 120 words, so 30 overlap
            chunks.append("Page " + str(page_number) + ": " + text)
            ids.append("chunk-" + str(len(ids)))
        page_number = page_number + 1
    collection.upsert(ids=ids, documents=chunks, embeddings=embed(chunks))


def ask(question):
    """Answer one question from the PDF."""
    # Retrieve: find the 3 closest chunks
    results = collection.query(query_embeddings=embed([question]), n_results=3)
    context = "\n\n".join(results["documents"][0])

    # Augment and generate: give the chunks and the question to the model
    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": RULES},
            {"role": "user", "content": "Context:\n" + context + "\n\nQuestion: " + question},
        ],
        max_tokens=600,
        temperature=0,
        reasoning_effort="low",
    )
    return response.choices[0].message.content


prepare()      # runs once, when the file is first used
