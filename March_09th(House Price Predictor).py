import numpy as np
from sklearn.linear_model import LinearRegression

# Dataset
# Size (sq ft) vs Price
X = np.array([500, 800, 1000, 1200, 1500]).reshape(-1, 1)
y = np.array([100000, 150000, 200000, 250000, 300000])

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict for new house
new_size = [[1100]]
predicted_price = model.predict(new_size)

print("Predicted Price:", predicted_price[0])