import numpy as np
from sklearn.ensemble import IsolationForest

def detect_anomalies(metrics):
    if not metrics:
        return []

    data = np.array(metrics)

    model = IsolationForest(contamination=0.1, random_state=42)
    model.fit(data)

    predictions = model.predict(data)
    return predictions.tolist()
