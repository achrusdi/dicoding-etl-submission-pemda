import pandas as pd
from unittest.mock import patch
from utils.load import save_csv, save_postgres


def test_save_csv():
    df = pd.DataFrame({"A": [1]})
    save_csv(df)


@patch("utils.load.create_engine")
@patch("pandas.DataFrame.to_sql")
def test_save_postgres(mock_to_sql, mock_engine):
    df = pd.DataFrame({"A": [1]})

    save_postgres(df)

    assert mock_to_sql.called
