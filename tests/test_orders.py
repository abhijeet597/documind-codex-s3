from orders import find_order, list_orders


def test_known_order_is_found():
    assert find_order("ORD-1002")["customer"] == "Ben Lim"


def test_unknown_order_returns_none():
    assert find_order("ORD-9999") is None


def test_list_returns_orders_with_the_status_in_id_order():
    ids = [row["order_id"] for row in list_orders("shipped")]
    assert ids == ["ORD-1001", "ORD-1005"]


def test_list_leaves_out_archived_orders():
    ids = [row["order_id"] for row in list_orders("delivered")]
    assert ids == ["ORD-1003"]


def test_list_is_empty_for_an_unknown_status():
    assert list_orders("lost") == []

def test_quote_in_the_id_cannot_reveal_an_archived_order():
    assert find_order("ORD-1004' --") is None
