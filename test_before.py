from before import second_quickest, squares_used


def test_squares_used():
    assert squares_used(["tomato", None, "basil"]) == 2
    assert squares_used([]) == 0


def test_second_quickest():
    assert second_quickest({"radish": 25, "spinach": 40, "carrot": 54}) == "spinach"
    assert second_quickest({"radish": 25}) is None
