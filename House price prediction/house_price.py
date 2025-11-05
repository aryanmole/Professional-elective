import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

data = pd.read_csv("Housing.csv")

print(data.head())

X = data[['sqft_living', 'bedrooms', 'bathrooms', 'floors', 'sqft_lot']]
y = data['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\nModel Evaluation:")
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

print("\n--- Predict House Price ---")
area = float(input("Enter house area in sqft (sqft_living): "))
bedrooms = int(input("Enter number of bedrooms: "))
bathrooms = float(input("Enter number of bathrooms: "))
floors = float(input("Enter number of floors: "))
lot = float(input("Enter lot size in sqft (sqft_lot): "))

new_house = [[area, bedrooms, bathrooms, floors, lot]]
predicted_price = model.predict(new_house)

print(f"\nEstimated House Price: ${predicted_price[0]:,.2f}")
