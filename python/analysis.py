import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('../data/ride_sharing_data_1000.csv')

print(df.head())

# Total Revenue
print("Total Revenue:", df['Fare_Amount'].sum())

# Rides per City
print(df['City'].value_counts())

# Plot
df['City'].value_counts().plot(kind='bar', title='Rides per City')
plt.show()
