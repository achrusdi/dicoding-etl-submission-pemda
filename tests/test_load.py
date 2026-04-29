import pandas as pd
from unittest.mock import patch, MagicMock
from utils.load import save_csv, save_postgres, save_google_sheets

patch("pandas.DataFrame.to_csv")
def test_save_csv():
    df = pd.DataFrame({"A": [1]})
    save_csv(df)


@patch("utils.load.create_engine")
@patch("pandas.DataFrame.to_sql")
def test_save_postgres(mock_to_sql, mock_engine):
    df = pd.DataFrame({"A": [1]})

    save_postgres(df)

    assert mock_to_sql.called


@patch("utils.load.gspread.authorize")
@patch("utils.load.Credentials.from_service_account_file")
def test_save_google_sheets(mock_creds, mock_authorize):
    df = pd.DataFrame(
        {
            "Title": ["Shirt"],
            "Price": [160000],
            "Rating": [4.5],
            "timestamp": [pd.Timestamp("2024-01-01")],
        }
    )

    mock_worksheet = MagicMock()

    mock_spreadsheet = MagicMock()
    mock_spreadsheet.sheet1 = mock_worksheet

    mock_client = MagicMock()
    mock_client.open.return_value = mock_spreadsheet

    mock_authorize.return_value = mock_client

    save_google_sheets(df)

    assert mock_worksheet.clear.called
    assert mock_worksheet.update.called
