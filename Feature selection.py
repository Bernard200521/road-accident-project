import pandas as pd
from sklearn.model_selection import train_test_split

# Load your cleaned dataset
df = pd.read_csv("cleaned_road_accidents.csv")

# Drop rows where target (Accident_Severity_Code) is missing
df_model = df.dropna(subset=['Accident_Severity_Code'])

# Select features for the model by dropping irrelevant columns
X = df_model.drop([
    'Accident_Severity', 'Accident_Severity_Code', 'State_Name', 'City_Name', 'Month', 'Time_Of_Day'
], axis=1)

# Target variable - convert to integer
y = df_model['Accident_Severity_Code'].astype(int)

# Split dataset into training (80%) and testing (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training set shape:", X_train.shape)
print("Test set shape:", X_test.shape)
