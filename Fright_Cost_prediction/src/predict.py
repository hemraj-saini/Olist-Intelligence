from pathlib import Path
import joblib
import pandas as pd

from data_cleaning import data_clean
from feature_engineering import create_features


class FreightPredictor:

    def __init__(self):

        base_dir = Path(__file__).resolve().parents[1]

        model_path = base_dir / "models" / "freight_cost_model.pkl"

        self.pipeline = joblib.load(model_path)

    def predict(self, df: pd.DataFrame):

        # Data Cleaning
        df = data_clean(df)

        # Feature Engineering
        df = create_features(df)

        # Prediction
        prediction = self.pipeline.predict(df)

        result = df.copy()
        result["Predicted_Freight_Cost"] = prediction

        return result