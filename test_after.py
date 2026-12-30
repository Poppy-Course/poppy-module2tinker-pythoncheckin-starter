from after import count_by_crop, quickest_that_fit


def test_count_by_crop():
    assert count_by_crop(["tomato", None, "tomato", "basil"]) == {"tomato": 2, "basil": 1}
    assert count_by_crop([None]) == {}


def test_quickest_that_fit():
    crops = [
        {"name": "pumpkin", "days": 100, "squares": 2},
        {"name": "radish", "days": 25, "squares": 1},
        {"name": "marigold", "days": 50, "squares": 1},
        {"name": "beet", "days": 50, "squares": 1},
    ]
    assert quickest_that_fit(crops, 1) == ["radish", "beet", "marigold"]
    assert quickest_that_fit(crops, 0) == []
