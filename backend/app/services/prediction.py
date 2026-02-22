import numpy as np
from sklearn.linear_model import LinearRegression

def predict_capacity_growth(capacity_data):
    if len(capacity_data) < 2:
        return None

    X = np.arange(len(capacity_data)).reshape(-1, 1)
    y = np.array(capacity_data)

    model = LinearRegression()
    model.fit(X, y)

    future = np.array([[len(capacity_data) + 10]])
    prediction = model.predict(future)

    return float(prediction[0])
