import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned data
df = pd.read_csv("cleaned_road_accidents.csv")

#

# Accident Severity Counts
sns.countplot(data=df, x='Accident_Severity')
plt.title("Accident Severity Distribution")
plt.show()

# Fatalities vs Casualties scatter plot
sns.scatterplot(x='Number_Of_Casualties', y='Number_Of_Fatalities', data=df)
plt.title("Casualties vs Fatalities")
plt.show()

# Distribution of accidents by Time of Day
sns.countplot(data=df, x='Time_Of_Day')
plt.title("Accidents by Time of Day")
plt.show()
