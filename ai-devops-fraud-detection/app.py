
from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Load the trained model
model = joblib.load("model/fraud_model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    
    data = request.get_json()
    amount = data.get("amount", 0)

    
    features = {
        'amount': amount,
        'location_UK': 0,
        'location_USA': 0,
        'device_type_Mobile': 0,
        'device_type_Tablet': 0
    }
    

    df = pd.DataFrame([features])

 
    prediction = model.predict(df)[0]
    is_fraud = bool(prediction)

   
    return jsonify({"fraud": is_fraud})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
