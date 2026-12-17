# bluekite.py - answers questions from the BlueKite PDF, using RAG
from urllib.request import urlretrieve

import chromadb
from google import genai
from groq import Groq
from pypdf import PdfReader

PDF_URL = "https://raw.githubusercontent.com/sridhar-praxis/pdfs-for-RAG-demos/main/bluekite_mobility.pdf"

RULES = """Answer the question using ONLY the context you are given, in one or two short sentences of plain text.
If the answer is not in the context, reply only with: I could not find that in the document."""

groq_client = Groq()              # finds GROQ_API_KEY by itself
gemini_client = genai.Client()    # finds GEMINI_API_KEY by itself
collection = chromadb.Client().get_or_create_collection("bluekite")


def embed(texts):
    """Turn a list of texts into a list of embeddings."""
    response = gemini_client.models.embed_content(model="gemini-embedding-001", contents=texts)
    vectors = []
    for item in response.embeddings:
        vectors.append(item.values)
    return vectors


def prepare():
    """Load the PDF, chunk it, embed the chunks and store them in Chroma."""
    urlretrieve(PDF_URL, "bluekite.pdf")                 # download the PDF from GitHub
    page = PdfReader("bluekite.pdf").pages[0]            # this PDF has only one page
    words = page.extract_text().split()

    chunks = []
    ids = []
    for start in range(0, len(words), 30):               # a new chunk every 30 words
        chunks.append(" ".join(words[start:start + 40])) # 40 words, so 10 overlap
        ids.append("chunk-" + str(len(ids)))
    collection.upsert(ids=ids, documents=chunks, embeddings=embed(chunks))


def reply(message):
    """Answer one question from the PDF."""
    # Retrieve: find the 2 closest chunks
    results = collection.query(query_embeddings=embed([message]), n_results=2)
    context = "\n\n".join(results["documents"][0])

    # Augment and generate: give the chunks and the question to the model
    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": RULES},
            {"role": "user", "content": "Context:\n" + context + "\n\nQuestion: " + message},
        ],
        max_tokens=600,
        temperature=0,
        reasoning_effort="low",
    )
    return response.choices[0].message.content


prepare()      # runs once, when the file is first used
