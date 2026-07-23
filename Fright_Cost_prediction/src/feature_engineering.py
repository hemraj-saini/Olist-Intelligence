import pandas as pd
import numpy as np
from distance import calculate_distance

def create_features(df):

        df = df.copy()
        
        if 'product_volume_cm3' not in df.columns:

                df["product_volume_cm3"] = (
                        df["product_length_cm"]
                        * df["product_height_cm"]
                        * df["product_width_cm"]
                )
        # Density
        
        if "density" not in df.columns:
                df["density"] = (
                    df["product_weight_g"]
                    / df["product_volume_cm3"]
                )
        # Same State
        
        if "same_state" not in df.columns:
                df["same_state"] = (
                    df["customer_state"] == df["seller_state"]
                ).astype(int)

        # Price Per KG
        
        if "price_per_kg" not in df.columns:
                df["price_per_kg"] = (
                    df["price"]
                    / df["product_weight_g"]
                ) 
        # Price Per Volume
        
        if "price_per_volume" not in df.columns:
                df["price_per_volume"] = (
                    df["price"]
                    / df["product_volume_cm3"]
                )
        # Log Weight
        
        if "log_weight" not in df.columns:
                df["log_weight"] = np.log1p(df["product_weight_g"])

        # Log Volume
        
        if "log_volume" not in df.columns:
                df["log_volume"] = np.log1p(df["product_volume_cm3"])

        # Date Features
        
        if "order_purchase_timestamp" in df.columns:
                df["order_purchase_timestamp"] = pd.to_datetime(
                    df["order_purchase_timestamp"]
                )

                if "purchase_month" not in df.columns:
                    df["purchase_month"] = df["order_purchase_timestamp"].dt.month

        
        df.dropna(inplace=True)
        
        # Distance

        df=calculate_distance(df)

        return df
