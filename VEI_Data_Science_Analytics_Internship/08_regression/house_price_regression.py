"""Linear regression example using a small illustrative housing dataset."""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# Synthetic illustrative data: area in square feet, price in thousands.
X = np.array([[600], [750], [800], [950], [1100], [1200], [1350], [1500],
              [1650], [1800], [1950], [2100]], dtype=float)
y = np.array([32, 39, 42, 48, 55, 59, 65, 71, 77, 83, 89, 95], dtype=float)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("Coefficient:", model.coef_[0])
print("Intercept:", model.intercept_)
print("MAE:", mean_absolute_error(y_test, predictions))
print("MSE:", mean_squared_error(y_test, predictions))
print("R2:", r2_score(y_test, predictions))
print("Estimated price for 1400 sq.ft (thousands):", model.predict([[1400]])[0])
