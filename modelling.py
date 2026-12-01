from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.model_selection import KFold, cross_validate, cross_val_predict
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import make_scorer, mean_absolute_error, r2_score
import numpy as np

def build_regression_pipeline(numeric_features, categorical_features, estimator):
    numeric = Pipeline([("imputer", SimpleImputer(strategy="median")),
                        ("scaler", StandardScaler())])
    categorical = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                            ("onehot", OneHotEncoder(handle_unknown="ignore"))])
    pre = ColumnTransformer([
        ("num", numeric, numeric_features),
        ("cat", categorical, categorical_features)
    ])
    return Pipeline([("preprocess", pre), ("model", estimator)])

def evaluate_regressor(X, y, pipeline, folds=5, random_state=42):
    cv = KFold(n_splits=folds, shuffle=True, random_state=random_state)
    scores = cross_validate(pipeline, X, y, cv=cv,
                            scoring={"r2": "r2", "mae": "neg_mean_absolute_error",
                                     "rmse": "neg_root_mean_squared_error"},
                            return_train_score=False)
    pred = cross_val_predict(pipeline, X, y, cv=cv)
    return scores, pred

def default_regressors(random_state=42):
    return {
        "LinearRegression": LinearRegression(),
        "RandomForest": RandomForestRegressor(n_estimators=500, random_state=random_state,
                                               min_samples_leaf=2, n_jobs=-1),
        "GradientBoosting": GradientBoostingRegressor(random_state=random_state),
        "MLP": MLPRegressor(hidden_layer_sizes=(64, 32, 16), activation="relu",
                            solver="adam", early_stopping=True, max_iter=1000,
                            random_state=random_state)
    }
