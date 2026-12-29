# DocuMind

A small support assistant with two sources of information.

- `docs/` holds the policies. `retriever.py` searches them and `assistant.py` writes the answer.
- `support.db` holds the orders. `orders.py` looks them up and `build_db.py` creates the file.
- `app.py` is the Streamlit chat page.

Set up:

    python -m pip install -r requirements.txt
    python build_db.py
    python -m pytest -q

Ask one question: `python assistant.py "How many days do I have to return an item?"`
Open the app: `python -m streamlit run app.py`

Without `GEMINI_API_KEY`, the app runs in demo mode and returns the best passage word for word.
