from sklearn.metrics import r2_score,root_mean_squared_error,mean_absolute_error,mean_absolute_percentage_error
import pandas as pd


def evaluate_model(model,X_test,y_test):

        y_pred=model.predict(X_test)

        r2=r2_score(y_test,y_pred)*100
        rmse=root_mean_squared_error(y_test,y_pred)
        mae=mean_absolute_error(y_test,y_pred)
        mape=mean_absolute_percentage_error(y_test,y_pred)

        return {
                "R2": round(r2, 2),
                "MAE": round(mae, 2),
                "RMSE": round(rmse, 2),
                "MAPE": round(mape * 100, 2)
         }


def evaluate_all_models(models,X_test,y_test):
        results=[]

        for model_name,model in models.items():

                # Agar tuned model hai
                if isinstance(model, dict):
                        
                        model = model["model"]
                
                y_pred=model.predict(X_test)

                r2=r2_score(y_test,y_pred)*100
                rmse=root_mean_squared_error(y_test,y_pred)
                mae=mean_absolute_error(y_test,y_pred)
                mape=mean_absolute_percentage_error(y_test,y_pred)

                results.append({
                        "Model": model_name,
                        "R2": round(r2, 2),
                        "MAE": round(mae, 2),
                        "RMSE": round(rmse, 2),
                        "MAPE": round(mape * 100, 2)
                })

        return pd.DataFrame(results)

def compare_models(results):
        

        results = results.copy()

        # Higher is better
        
        results = results.sort_values(
                by=["R2", "MAPE", "RMSE", "MAE"],
                ascending=[False, True, True, True]
                ).reset_index(drop=True)
        

        return results

def get_top_models(results, threshold=1):
        """
        Select models whose R2 score is within `threshold`
        of the best model.

        Parameters
        ----------
        results : pd.DataFrame
                DataFrame containing Model, R2, RMSE, MAE, etc.

        threshold : float
                Maximum allowed R2 difference (default = 1%).

        Returns
        -------
        list
                Selected model names.
        """

        results = results.sort_values(
                by="R2",
                ascending=False
                ).reset_index(drop=True)

        best_r2 = results.loc[0, "R2"]

        selected_models = results[
                (best_r2 - results["R2"]) <= threshold
                ]["Model"].tolist()
        
        if len(selected_models) < 2:
                selected_models = results.head(2)["Model"].tolist()

        return selected_models



