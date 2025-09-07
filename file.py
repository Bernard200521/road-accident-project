import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned data
df = pd.read_csv("cleaned_road_accidents.csv")

# Quick look at the data
print(df.head())
print(df.info())
print(df.describe())

# Check distribution of target variable (Accident Severity)
plt.figure(figsize=(6,4))
sns.countplot(x='Accident_Severity_Code', data=df)
plt.title('Accident Severity Distribution')
plt.show()

# Plot Number of Fatalities vs. Number of Casualties
plt.figure(figsize=(6,4))
sns.scatterplot(x='Number_Of_Casualties', y='Number_Of_Fatalities', data=df)
plt.title('Fatalities vs Casualties')
plt.show()

# Top 10 states with most accidents
top_states = df['State_Name'].value_counts().head(10)
print("Top 10 States by Number of Accidents:")
print(top_states)

plt.figure(figsize=(10,5))
top_states.plot(kind='bar')
plt.title('Top 10 States by Number of Accidents')
plt.xlabel('State')
plt.ylabel('Number of Accidents')
plt.show()

# Correlation heatmap (numerical features only)
plt.figure(figsize=(12,8))
corr = df.select_dtypes(include=['int64', 'float64']).corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()
