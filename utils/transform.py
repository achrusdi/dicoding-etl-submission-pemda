import pandas as pd
import re


def clean_price(price):
    if pd.isna(price):
        return None

    price = str(price)
    price = price.replace("$", "").strip()

    try:
        num = float(price)
        return float(num * 16000)
    except:
        return None


def clean_rating(rating):
    if pd.isna(rating):
        return None

    rating = str(rating)

    match = re.search(r"(\d+\.?\d*)", rating)
    return float(match.group(1)) if match else None


def clean_colors(text):
    if pd.isna(text):
        return None

    text = str(text)

    match = re.search(r"(\d+)", text)
    return int(match.group(1)) if match else None


def clean_size(text):
    if pd.isna(text):
        return None

    return str(text).replace("Size: ", "").strip()


def clean_gender(text):
    if pd.isna(text):
        return None

    return str(text).replace("Gender: ", "").strip()


def transform_data(df):
    df = df.copy()

    df = df[
        (df["Title"] != "Unknown Product")
        & (df["Price"].notna())
        & (df["Rating"].notna())
        & (df["Colors"].notna())
        & (df["Size"].notna())
        & (df["Gender"].notna())
    ]

    df["Price"] = df["Price"].apply(clean_price)
    df["Rating"] = df["Rating"].apply(clean_rating)
    df["Colors"] = df["Colors"].apply(clean_colors)
    df["Size"] = df["Size"].apply(clean_size)
    df["Gender"] = df["Gender"].apply(clean_gender)

    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)

    # Set tipe data
    df["Title"] = df["Title"].astype("object")
    df["Price"] = df["Price"].astype("float64")
    df["Rating"] = df["Rating"].astype("float64")
    df["Colors"] = df["Colors"].astype("int64")
    df["Size"] = df["Size"].astype("object")
    df["Gender"] = df["Gender"].astype("object")

    return df
