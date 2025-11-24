import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Load data
df = pd.read_csv('data/car_data.csv')

# Feature engineering
df['Current_Year'] = 2020
df['Car_Age'] = df['Current_Year'] - df['Year']
df.drop(['Car_Name', 'Year', 'Current_Year'], axis=1, inplace=True)

# Convert categorical to dummy
df = pd.get_dummies(df, drop_first=True)

# Split
X = df.drop('Selling_Price', axis=1)
y = df['Selling_Price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Save model
with open('model/car_price_model.pkl', 'wb') as file:
    pickle.dump(model, file)