import joblib


class DetectionAgent:

    def __init__(self):
        self.model = joblib.load(
            "models/random_forest_ddos.joblib"
        )

        self.scaler = joblib.load(
            "models/standard_scaler.joblib"
        )

        print("Detection Agent initialized!")

    def predict(self, data):
        # Same scaling used during model training
        data_scaled = self.scaler.transform(data)

        # Prediction: 0 = BENIGN, 1 = DDoS
        prediction = self.model.predict(data_scaled)[0]

        # Probability of each class
        probabilities = self.model.predict_proba(data_scaled)[0]

        if prediction == 1:
            label = "DDoS"
            status = "THREAT"
            confidence = probabilities[1]
        else:
            label = "BENIGN"
            status = "NORMAL"
            confidence = probabilities[0]

        return {
            "prediction": int(prediction),
            "label": label,
            "status": status,
            "confidence": round(float(confidence), 4)
        }
