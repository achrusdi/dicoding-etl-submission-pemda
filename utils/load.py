from sqlalchemy import create_engine
import os
import gspread
from dotenv import load_dotenv
from google.oauth2.service_account import Credentials

load_dotenv()

def save_csv(df):
    try:
        df.to_csv("products.csv", index=False, encoding="utf-8")
        print("CSV saved successfully")

    except Exception as e:
        print("Error saving CSV:", e)


def save_postgres(df):
    try:
        db_user = os.getenv("DB_USER")
        db_password = os.getenv("DB_PASSWORD")
        db_host = os.getenv("DB_HOST")
        db_port = os.getenv("DB_PORT")
        db_name = os.getenv("DB_NAME")

        db_url = (
            f"postgresql://{db_user}:{db_password}"
            f"@{db_host}:{db_port}/{db_name}"
        )

        engine = create_engine(db_url)

        df.to_sql("products", engine, if_exists="replace", index=False)

        print("PostgreSQL saved successfully")

    except Exception as e:
        print("Postgres Error:", e)

def save_google_sheets(df):
    try:
        creds_file = os.getenv("GOOGLE_CREDENTIALS")
        sheet_name = os.getenv("GOOGLE_SHEET_NAME")

        scopes = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]

        creds = Credentials.from_service_account_file(
            creds_file,
            scopes=scopes
        )

        client = gspread.authorize(creds)
        spreadsheet = client.open(sheet_name)
        worksheet = spreadsheet.sheet1

        worksheet.clear()

        df_copy = df.copy()
        df_copy["timestamp"] = df_copy["timestamp"].dt.strftime("%Y-%m-%d %H:%M:%S")

        data = [df_copy.columns.tolist()] + df_copy.values.tolist()

        worksheet.update("A1", data)

        print("Google Sheets saved successfully")

    except Exception as e:
        print("Google Sheets Error:", e)