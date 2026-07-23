from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.base import BaseEstimator, TransformerMixin

def split_features_target(df):
        
        target = "freight_value"

        X = df.drop(columns=[target])
        y = df[target]

        return X, y

def split_data(X,y,test_size=0.2,random_state=42):
        
        
        return train_test_split(X,y,test_size=test_size,random_state=random_state)
        

class FrequencyEncoder(BaseEstimator, TransformerMixin):

        def fit(self, X, y=None):

                self.frequency_maps_ = {}

                for col in X.columns:
                        self.frequency_maps_[col] = X[col].value_counts(normalize=True)

                return self

        def transform(self, X):

                X = X.copy()

                for col in X.columns:
                        X[col] = X[col].map(self.frequency_maps_[col]).fillna(0)
                

                return X
        def get_feature_names_out(self, input_features=None):

                return input_features


def column_transformer(X_train):

        num_col=X_train.select_dtypes(include=["number"]).columns.tolist()
        cat_col=X_train.select_dtypes(include=["str","category"]).columns.tolist()

        preprocessor = ColumnTransformer(
                transformers=[
                        
                        ("num", StandardScaler(), num_col),
                        ("cat", FrequencyEncoder(), cat_col)
                ]
        )
        

        return preprocessor
        
        
def create_pipeline(model,X_train):

        pipe = Pipeline(
                steps=[
                        ("preprocessor", column_transformer(X_train)),
                        ("model", model),
                ]
        )

        return pipe
        