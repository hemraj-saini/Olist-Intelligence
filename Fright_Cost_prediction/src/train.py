from sklearn.linear_model import LinearRegression,Lasso,Ridge
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from xgboost import XGBRegressor
from catboost import CatBoostRegressor
from lightgbm import LGBMRegressor

from sklearn.model_selection import cross_val_score

import pandas as pd

from preprocessing import create_pipeline


def get_models():
    """
    Returns all regression models.
    """

    models = {
        "Linear Regression": LinearRegression(),

        "Extra Trees": ExtraTreesRegressor(random_state=42),

        "XGBoost": XGBRegressor(random_state=42),

        "CatBoost": CatBoostRegressor(verbose=0,random_state=42),

        "LightGBM": LGBMRegressor(random_state=42),
    }

    return models


def train_models(X_train, y_train):
    """
    Train all models and perform Cross Validation.
    """

    results = []
    trained_models = {}

    models = get_models()

    for model_name, model in models.items():

        print(f"Training {model_name}...")

        pipeline = create_pipeline(model,X_train)

        pipeline.fit(X_train, y_train)

        cv_score = cross_val_score(
            pipeline,
            X_train,
            y_train,
            cv=5,
            scoring="r2",
            n_jobs=-1
        ).mean()

        trained_models[model_name] = pipeline

        results.append({
            "Model": model_name,
            "CV_R2": round(cv_score, 4)
        })

    results = (
        pd.DataFrame(results)
        .sort_values("CV_R2", ascending=False)
        .reset_index(drop=True)
    )

    return trained_models, results