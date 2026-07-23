import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)


def data_clean(df):

        #remove Duplicates

        df.drop_duplicates(inplace=True)

        #target remove null value

        if "freight_value" in df.columns:
               
                df.dropna(subset=["freight_value"], inplace=True)
                df=df[df["freight_value"] >0]
        # Remove Impossible Values

        positive_cols = [
                "price",
                "product_weight_g",
                "product_length_cm",
                "product_height_cm",
                "product_width_cm"
        ]

        for col in positive_cols:
                
                df = df[df[col] > 0]

        # Category Cleaning
        
        df["customer_state"] = (
        df["customer_state"].fillna("UNKNOWN")
        .str.strip()
        .str.upper()
        )

        df["seller_state"] = (
        df["seller_state"]
        .fillna("UNKNOWN")
        .str.strip()
        .str.upper()
    )

        
        # missing value handle

        cols = [
            "customer_lat",
            "customer_lng",
            "seller_lat",
            "seller_lng"
        ]

        missing_percentage = (
            df[cols].isnull().any(axis=1).sum() / len(df)) * 100

        if missing_percentage <= 4:
            logging.info(
                f"Missing coordinate rows: {missing_percentage:.2f}% (Accepted)"
            )
            df = df.dropna(subset=cols)
        else:
            logging.error(
                f"Missing coordinate rows: {missing_percentage:.2f}% (Threshold Exceeded)"
            )
            raise ValueError(
                f"Coordinate columns contain {missing_percentage:.2f}% missing values. "
                "Threshold is 4%. Please handle them manually."
            )
        #reset Index

        df = df.reset_index(drop=True)

        return df

