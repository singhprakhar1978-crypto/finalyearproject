import numpy as np
from sklearn.linear_model import LinearRegression

class WeatherPredictor:
    def __init__(self):
        # Synthetic Historical Dataset for B.Tech Demo
        # Features: [Today's Temp, Today's Humidity]
        self.X_train = np.array([
            [20, 50], [25, 60], [30, 70], [35, 80], [15, 40],
            [10, 30], [22, 55], [28, 65], [32, 75], [18, 45],
            [40, 85], [5, 20], [12, 35], [38, 78], [26, 58]
        ])
        
        # Target: [Tomorrow's Temperature]
        self.y_train = np.array([
            21, 26, 29, 36, 16, 
            11, 23, 27, 33, 19,
            41, 6, 13, 37, 27
        ])
        
        # Initialize and train the Supervised ML Model
        self.model = LinearRegression()
        self.model.fit(self.X_train, self.y_train)

    def predict_tomorrow(self, current_temp, current_humidity):
        """Predicts tomorrow's temperature based on today's live data."""
        input_data = np.array([[current_temp, current_humidity]])
        prediction = self.model.predict(input_data)
        return round(prediction[0], 2)