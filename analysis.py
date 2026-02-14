import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data.csv")

print("Dataset Shape:", df.shape)
print(df.head())

# Data Cleaning
df.dropna(inplace=True)

# Top 10 countries producing content
top_countries = df['country'].value_counts().head(10)

# Plot
plt.figure()
top_countries.plot(kind='bar')
plt.title("Top 10 Content Producing Countries")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("images/countries.png")
plt.show()
