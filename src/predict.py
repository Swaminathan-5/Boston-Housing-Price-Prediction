import pandas as pd
import joblib

def predict(sample, model_path="../src/boston_model.joblib"):
    model = joblib.load(model_path)
    df = pd.DataFrame([sample])
    prediction = model.predict(df)
    print(f"Predicted house price: {prediction[0]:.2f} (in $1000s)")

if __name__ == "__main__":
    # Replace the values below with your own feature values
    sample = {
        "CRIM": 0.1, "ZN": 18.0, "INDUS": 2.31, "CHAS": 0.0, "NOX": 0.538,
        "RM": 6.575, "AGE": 65.2, "DIS": 4.09, "RAD": 1.0, "TAX": 296.0,
        "PTRATIO": 15.3, "B": 396.9, "LSTAT": 4.98
    }
    predict(sample)