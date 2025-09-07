import pandas as pd
import numpy as np

# Load CSV files
accidents = pd.read_csv("india_road_accident_kaggle.csv")
coords = pd.read_csv("India States.csv")

# Standardize column names
accidents.columns = accidents.columns.str.strip().str.title().str.replace(" ", "_")
coords.columns = coords.columns.str.strip().str.title()

# Strip and title-case state names for merging
accidents['State_Name'] = accidents['State_Name'].str.strip().str.title()
coords['State'] = coords['State'].str.strip().str.title()

# Merge accident data with coordinates
merged_df = accidents.merge(coords, left_on='State_Name', right_on='State', how='left')

# Drop rows with missing coordinates
merged_df.dropna(subset=['Latitude', 'Longitude'], inplace=True)

# Fill missing values in less important columns (optional)
merged_df['Traffic_Control_Presence'].fillna('Unknown', inplace=True)
merged_df['Driver_License_Status'].fillna('Unknown', inplace=True)

# Feature Engineering: Convert categorical to numerical
merged_df['Alcohol_Involvement'] = merged_df['Alcohol_Involvement'].map({'Yes': 1, 'No': 0})
merged_df['Accident_Severity_Code'] = merged_df['Accident_Severity'].map({
    'Minor': 1,
    'Major': 2,
    'Fatal': 3
})

# Encode other categorical features using one-hot encoding
categorical_features = ['Weather_Conditions', 'Road_Type', 'Road_Condition',
                        'Lighting_Conditions', 'Accident_Location_Details', 'Day_Of_Week']

merged_df = pd.get_dummies(merged_df, columns=categorical_features)

# Save cleaned version (optional)
merged_df.to_csv("cleaned_road_accidents.csv", index=False)

# Display result
print("✅ Data cleaned and preprocessed. Shape:", merged_df.shape)
