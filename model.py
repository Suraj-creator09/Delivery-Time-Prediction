
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# Load dataset
data = pd.read_csv("DTP_dataset.csv")

# Clean dataset
data = data.dropna()
data = data.drop_duplicates()

# Prepare features and target
X = data[
    [
        "Distance_km",
        "Area",
        "Weather",
        "Vehicle_Type",
        "Preparation_Time_min"
    ]
]

y = data["Delivery_Time_min"]

# Convert categorical columns into numerical values
X = pd.get_dummies(
    X,
    columns=["Area", "Weather", "Vehicle_Type"],
    dtype=int
)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LinearRegression().fit(X_train, y_train)

# Make predictions
prediction = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, prediction)
r2 = r2_score(y_test, prediction)

# Store feature column names
feature_columns = X.columns.tolist()

print("SmartDeliver model training completed.")
print(f"Mean Absolute Error: {mae:.2f} min")
print(f"R² Score: {r2:.2f}")
