import optuna
import os
import joblib
from sklearn.model_selection import cross_val_score

from train import get_models
from preprocessing import create_pipeline
from evaluation import compare_models

def get_param_space(trial, model_name):
        

        

        if model_name == "Extra Trees":

                return {
                        "n_estimators": trial.suggest_int("n_estimators",100,500),
                        "max_depth": trial.suggest_int("max_depth",5,30)
                }

        elif model_name == "XGBoost":

                return {

                        "n_estimators": trial.suggest_int("n_estimators",100,500),
                        "learning_rate": trial.suggest_float("learning_rate",0.01,0.3),

                        "max_depth": trial.suggest_int("max_depth",3,10)
                }

        elif model_name == "CatBoost":

                return {
                        "iterations": trial.suggest_int("iterations",100,500),

                        "learning_rate": trial.suggest_float("learning_rate",0.01,0.3),

                        "depth": trial.suggest_int("depth",4,10)

                }

        elif model_name == "LightGBM":

                return {
                        "n_estimators": trial.suggest_int("n_estimators",100,500),

                        "learning_rate": trial.suggest_float("learning_rate",0.01,0.3),

                        "max_depth": trial.suggest_int("max_depth",3,10)
                }

        else:

                raise ValueError("Model not supported")

def objective(trial,model_name,X_train,y_train):
        
        models = get_models()

        model = models[model_name]

        params = get_param_space(trial,model_name)

        model.set_params(**params)

        pipeline = create_pipeline(model,X_train)

        score = cross_val_score(pipeline,X_train,y_train,cv=5,scoring="r2",n_jobs=-1).mean()

        return score

def tune_model(model_name,X_train,y_train,n_trials=30):

        # Study create
        study = optuna.create_study(direction="maximize")

        # Optuna yahin se start hota hai
        study.optimize(lambda trial: objective(trial,model_name,X_train,y_train),n_trials=n_trials)


        # Fresh model
        best_model = get_models()[model_name]

        # Best parameters set
        best_model.set_params(**study.best_params)

        # Pipeline create
        pipeline = create_pipeline(best_model, X_train)

        # Train model with best parameters
        pipeline.fit(X_train, y_train)

        return {
                "model": pipeline,
                "params": study.best_params,
                "score": study.best_value
        }
        


def tune_best_models(evaluation_result,X_train,y_train,top_n=2):

        evaluation_result = compare_models(evaluation_result)

        top_models = evaluation_result.head(top_n)

        tuned_models = {}

        for model_name in top_models["Model"]:

                print(f"Tuning {model_name}...")

                tuned_models[model_name] = tune_model(model_name,X_train,y_train,n_trials=20)

        return tuned_models


def get_best_model(tuned_result):
        
        tuned_result = tuned_result.sort_values(by="R2",ascending=False)

        return tuned_result.iloc[0]['Model']

def save_best_model(tuned_models,best_model_name,save_path="models"):

        os.makedirs(save_path,exist_ok=True)

        model = tuned_models[best_model_name]["model"]

        joblib.dump(model,os.path.join(save_path,"freight_cost_model.pkl"))

        print("Model Saved Successfully")
