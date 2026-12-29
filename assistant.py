"""Turns retrieved passages into an answer."""
import os
import sys

from retriever import search

MODEL = "gemini-3.5-flash-lite"
NO_ANSWER = "I could not find this in the support documents."


def build_prompt(question, chunks):
    """Put the retrieved passages and the question into one prompt."""
    context = "\n\n".join(f"{c['title']}: {c['text']}" for c in chunks)
    return f"Answer using only this context.\n\n{context}\n\nQuestion: {question}"


def ask(question):
    """Answer with Gemini, or with the best passage when no API key is set."""
    chunks = search(question)
    if not chunks:
        return NO_ANSWER
    if not os.getenv("GEMINI_API_KEY"):
        return "[demo mode] " + chunks[0]["text"]

    from google import genai

    client = genai.Client()
    reply = client.models.generate_content(model=MODEL, contents=build_prompt(question, chunks))
    return reply.text


if __name__ == "__main__":
    print(ask(" ".join(sys.argv[1:])))
