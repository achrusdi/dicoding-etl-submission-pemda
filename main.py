from utils.extract import scrape_all
from utils.transform import transform_data
from utils.load import save_csv, save_postgres, save_google_sheets


def main():
    print("Extracting data...")
    raw_df = scrape_all()

    print("Transforming data...")
    clean_df = transform_data(raw_df)
    print(clean_df.dtypes)

    print("Loading CSV...")
    save_csv(clean_df)

    print("Loading PostgreSQL...")
    save_postgres(clean_df)
    
    print("Loading Google Sheets...")
    save_google_sheets(clean_df)

    print("ETL selesai.")

if __name__ == "__main__":
    main()
