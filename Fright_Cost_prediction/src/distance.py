import pandas as pd
import numpy as np

def calculate_distance(df):

        required_cols = [
            "customer_lat",
            "customer_lng",
            "seller_lat",
            "seller_lng"
        ]
        
        if ("distance_km" not in df.columns and all((col in df.columns for col in required_cols))):

                R = 6371

                lat1 = np.radians(df["customer_lat"])
                lon1 = np.radians(df["customer_lng"])

                lat2 = np.radians(df["seller_lat"])
                lon2 = np.radians(df["seller_lng"])

                dlat = lat2 - lat1
                dlon = lon2 - lon1

                a = (
                    np.sin(dlat / 2) ** 2
                    + np.cos(lat1)
                    * np.cos(lat2)
                    * np.sin(dlon / 2) ** 2
                )

                c = 2 * np.arcsin(np.sqrt(a))

                df["distance_km"] = R * c
                

        return df
