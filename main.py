# TEST LOAD
import joblib


model = joblib.load("Model/phishing_rf_model.pkl")
print(model.predict(x_test[:5]))
print(y_test[:5].values)