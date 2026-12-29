from assistant import NO_ANSWER, ask


def test_question_outside_the_documents_gets_no_answer(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert ask("What is the capital of France?") == NO_ANSWER


def test_question_in_the_documents_still_gets_an_answer(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert "30 days" in ask("How many days do I have to return an item?")


def test_empty_question_gets_no_answer(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert ask("") == NO_ANSWER
