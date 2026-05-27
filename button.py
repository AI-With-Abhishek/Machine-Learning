import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

# Dummy training data
X = np.array([[500], [1000], [1500], [2000], [2500]])
y = np.array([100000, 200000, 300000, 400000, 500000])

# Train model
model = LinearRegression()
model.fit(X, y)

# Streamlit UI
st.title("🏠 House Price Prediction App")

area = st.number_input("Enter house area (sq ft)", min_value=100)

if st.button("Predict Price"):
    prediction = model.predict([[area]])
    st.success(f"Estimated Price: ₹ {int(prediction[0])}")