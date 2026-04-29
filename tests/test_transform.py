import pandas as pd
from utils.transform import (
    clean_price,
    clean_rating,
    clean_colors,
    clean_size,
    clean_gender,
    transform_data,
)


def test_clean_price():
    assert clean_price("$10") == 160000.0
    assert clean_price(None) is None


def test_clean_rating():
    assert clean_rating("Rating: 4.5") == 4.5
    assert clean_rating(None) is None


def test_clean_colors():
    assert clean_colors("3 Colors") == 3
    assert clean_colors(None) is None


def test_clean_size():
    assert clean_size("Size: XL") == "XL"
    assert clean_size(None) is None


def test_clean_gender():
    assert clean_gender("Gender: Men") == "Men"
    assert clean_gender(None) is None


def test_transform_data():
    df = pd.DataFrame(
        {
            "Title": ["Shirt"],
            "Price": ["$10"],
            "Rating": ["4.5"],
            "Colors": ["3 Colors"],
            "Size": ["Size: XL"],
            "Gender": ["Gender: Men"],
        }
    )

    result = transform_data(df)

    assert len(result) == 1
    assert result["Price"].iloc[0] == 160000.0
    assert result["Colors"].iloc[0] == 3
