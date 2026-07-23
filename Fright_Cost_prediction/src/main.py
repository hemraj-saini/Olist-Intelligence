from data_loader import data_load
from data_cleaning import data_clean
from feature_engineering import create_features
from preprocessing import split_features_target,split_data
from train import train_models
from evaluation import evaluate_all_models
from hyperparameter_tuning import tune_best_models,get_best_model,save_best_model


#load data
fright_df=data_load()

#clean data

freight_df=data_clean(fright_df)

#create feature

freight_df=create_features(freight_df)

#split feature and target

X,y=split_features_target(freight_df)

#split train and test

X_train,X_test,y_train,y_test=split_data(X,y,test_size=0.2,random_state=42)

# train model

trained_models,cv_results = train_models(X_train,y_train)

# Evaluate Models

evaluation_result = evaluate_all_models(trained_models,X_test,y_test)

# compare modles

compare_results=compare_models(evaluation_result)

# Hyperparameter Tuning

tuned_models = tune_best_models(compare_results,X_train,y_train)

# evaluation tuning models

tuned_result = evaluate_all_models(tuned_models,X_test,y_test)

# Best Model Select

best_model_name = get_best_model(tuned_result)

# Save Model

save_best_model(tuned_models,best_model_name)



