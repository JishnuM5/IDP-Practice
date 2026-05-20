import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline

# Generate synthetic data
np.random.seed(0)
X = np.sort(5 * np.random.rand(20, 1), axis=0)
y = np.sin(X).ravel() + np.random.normal(0, 0.2, X.shape[0])

# Plot the original data
plt.scatter(X, y, color="black", label="Data")

# Linear regression (degree=1)
model_high_bias = LinearRegression()
model_high_bias.fit(X, y)
plt.plot(X, model_high_bias.predict(X), color="blue")

# Polynomial regression (degree=10)
model_high_variance = make_pipeline(PolynomialFeatures(10), LinearRegression())
model_high_variance.fit(X, y)
X_fit = np.linspace(0, 5, 100).reshape(-1, 1)
plt.plot(X_fit, model_high_variance.predict(X_fit), color="red")

# Add labels and legend
plt.xlabel("X")
plt.ylabel("y")
plt.legend()
plt.title("Bias-Variance Tradeoff Demo")
plt.show()
