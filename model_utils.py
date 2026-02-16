import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, r2_score

def train_model(data, target_column):

    # Separate features and target
    X = data.drop(target_column, axis=1)
    y = data[target_column]

    # Handle categorical features
    X = pd.get_dummies(X)

    # Check if classification or regression
    if y.nunique() <= 10 and y.dtype != 'float64':
        problem_type = "classification"
    else:
        problem_type = "regression"

    # Encode target if classification and not numeric
    if problem_type == "classification" and y.dtype == "object":
        le = LabelEncoder()
        y = le.fit_transform(y)
        joblib.dump(le, "label_encoder.pkl")

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Choose model automatically
    if problem_type == "classification":
        model = RandomForestClassifier()
    else:
        model = RandomForestRegressor()

    model.fit(X_train, y_train)

    # Evaluate
    if problem_type == "classification":
        score = accuracy_score(y_test, model.predict(X_test))
    else:
        score = r2_score(y_test, model.predict(X_test))

    # Save model & scaler
    joblib.dump(model, "risk_model.pkl")
    joblib.dump(scaler, "scaler.pkl")
    joblib.dump(X.columns.tolist(), "feature_columns.pkl")

    return score, problem_type
