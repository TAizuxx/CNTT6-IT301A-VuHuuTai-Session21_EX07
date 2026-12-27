from don_cua_khach import insert_position, orders_of


def test_empty_list():
    assert insert_position([], "KH03") == 0
    assert orders_of([], "KH03") == []


def test_customer_outside_all_keys():
    smaller_case = [("KH03", "GH1"), ("KH05", "GH2")]
    assert orders_of(smaller_case, "KH01") == []
    assert insert_position(["KH03", "KH05"], "KH01") == 0

    greater_case = [("KH01", "GH1"), ("KH03", "GH2")]
    assert orders_of(greater_case, "KH09") == []
    assert insert_position(["KH01", "KH03"], "KH09") == 2


def test_multiple_orders_in_middle():
    orders = [("KH01", "GH1"), ("KH03", "GH2"), ("KH03", "GH3"),
              ("KH03", "GH4"), ("KH05", "GH5")]
    assert orders_of(orders, "KH03") == ["GH2", "GH3", "GH4"]
    assert insert_position([o[0] for o in orders], "KH03") == 1


def test_multiple_orders_at_end():
    orders = [("KH01", "GH1"), ("KH03", "GH2"), ("KH07", "GH3"), ("KH07", "GH4")]
    assert orders_of(orders, "KH07") == ["GH3", "GH4"]
    assert insert_position([o[0] for o in orders], "KH07") == 2
