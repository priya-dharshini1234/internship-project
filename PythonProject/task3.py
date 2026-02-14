import pandas as pd
import matplotlib.pyplot as plt

# ================= SAMPLE DATA =================
data = {
    "Subcategory": ["Gaming", "Ultrabook", "Business", "Student", "Budget"],
    "Average Price": [95000, 85000, 78000, 60000, 35000],
    "Average Rating": [3.8, 4.2, 3.5, 4.0, 4.3]
}

df = pd.DataFrame(data)

# ================= CREATE COMBO CHART =================
fig, ax1 = plt.subplots()

# Column chart for Average Price
ax1.bar(df["Subcategory"], df["Average Price"])
ax1.set_xlabel("Subcategory")
ax1.set_ylabel("Average Price (₹)")

# Create second Y-axis for Rating
ax2 = ax1.twinx()
ax2.plot(df["Subcategory"], df["Average Rating"], marker='o')
ax2.set_ylabel("Average Rating")

plt.title("Average Price vs Average Rating per Subcategory")

plt.show()