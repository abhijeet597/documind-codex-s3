from retriever import load_chunks, search


def test_every_heading_becomes_a_chunk():
    assert len(load_chunks()) == 7


def test_refund_question_finds_refund_section():
    assert search("How do I request a refund?")[0]["title"] == "Refunds"


def test_return_question_finds_returns_section():
    assert search("How many days do I have to return an item?")[0]["title"] == "Returns"
