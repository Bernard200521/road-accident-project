import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from sklearn.preprocessing import LabelEncoder
import joblib

# Load the cleaned data
df = pd.read_csv("cleaned_road_accidents.csv")

# Drop rows where target is missing
df = df.dropna(subset=['Accident_Severity_Code'])

# Encode categorical columns already one-hot encoded
categorical_cols = [
    'Weather_Conditions_Clear', 'Weather_Conditions_Foggy', 'Weather_Conditions_Hazy',
    'Weather_Conditions_Rainy', 'Weather_Conditions_Stormy',
    'Road_Type_National Highway', 'Road_Type_State Highway', 'Road_Type_Urban Road',
    'Road_Type_Village Road', 'Road_Condition_Damaged', 'Road_Condition_Dry',
    'Road_Condition_Under Construction', 'Road_Condition_Wet', 'Lighting_Conditions_Dark',
    'Lighting_Conditions_Dawn', 'Lighting_Conditions_Daylight', 'Lighting_Conditions_Dusk',
    'Accident_Location_Details_Bridge', 'Accident_Location_Details_Curve',
    'Accident_Location_Details_Intersection', 'Accident_Location_Details_Straight Road',
    'Day_Of_Week_Friday', 'Day_Of_Week_Monday', 'Day_Of_Week_Saturday',
    'Day_Of_Week_Sunday', 'Day_Of_Week_Thursday', 'Day_Of_Week_Tuesday',
    'Day_Of_Week_Wednesday'
]

# Encode remaining categorical features using LabelEncoder
categorical_to_encode = [
    'Vehicle_Type_Involved',
    'Driver_Gender',
    'Traffic_Control_Presence',
    'Driver_License_Status',
    'Month',
    'Time_Of_Day'
]

for col in categorical_to_encode:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])

# Target variable
y = df['Accident_Severity_Code'].astype(int)

# Drop non-feature columns
X = df.drop(columns=[
    'Accident_Severity',
    'Accident_Severity_Code',
    'State_Name',
    'City_Name',
    'State'
])

# Make sure feature matrix aligns with target
X = X.loc[y.index]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# ✅ Save the model
joblib.dump(model, "random_forest_accident_model.pkl")
print("Model saved as random_forest_accident_model.pkl")
