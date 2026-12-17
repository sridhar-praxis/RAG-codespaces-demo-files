# Module 4 demos: AI apps you can open in a browser

App demos for **Python for Generative AI and LLM Applications**.

**New to GitHub?** Follow the step-by-step tutorial from your trainer.

## Start here

1. **Make your own copy.** Open [this link](https://github.com/sridhar-praxis/RAG-codespaces-demo-files/fork) and click **Create fork**.
2. **Open a codespace.** In your copy, click **Code**, then the **Codespaces** tab, then **...**, then **New with options**.
3. Paste your `GROQ_API_KEY` and `GEMINI_API_KEY`, then click **Create codespace**.
4. When the setup has finished, type `python check_keys.py` in the terminal.

Never save your API keys in a file here. Everyone can see a public repository.

## The demos

| Demo | What it does | How to start it |
|---|---|---|
| `demo1_northstar` | Answers questions from the Northstar PDF | `cd demo1_northstar` then `uvicorn app:app` |
| `demo2_chatbot` | A simple chatbot | `cd demo2_chatbot` then `uvicorn app:app` |
| `demo3_bluekite` | A chatbot that knows the BlueKite PDF | `cd demo3_bluekite` then `uvicorn app:app` |

To stop a demo, press **Ctrl+C**. Then type `cd ..` to go back.

The demos download their PDFs from [pdfs-for-RAG-demos](https://github.com/sridhar-praxis/pdfs-for-RAG-demos).
