"""Finds the support passages that best match a question."""
import re
from pathlib import Path

DOCS_DIR = Path(__file__).parent / "docs"

# Common words that say nothing about the topic of a question.
STOP_WORDS = set("a an and are at by can do does for from how i if in is it me my of on or the to we what when where who why with you your".split())


def load_chunks():
    """Split every docs/*.md file into one chunk per '## ' heading."""
    chunks = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        for block in path.read_text(encoding="utf-8").split("## ")[1:]:
            title, text = block.split("\n", 1)
            chunks.append({"source": path.name, "title": title.strip(), "text": text.strip()})
    return chunks


def words(text):
    """Return the set of lowercase words in the text."""
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def search(question, top_k=2):
    """Return up to top_k chunks that share a meaningful word with the question."""
    asked = words(question) - STOP_WORDS
    scored = []
    for chunk in load_chunks():
        score = len(asked & words(chunk["title"] + " " + chunk["text"]))
        if score > 0:
            scored.append({**chunk, "score": score})
    scored.sort(key=lambda c: c["score"], reverse=True)
    return scored[:top_k]
