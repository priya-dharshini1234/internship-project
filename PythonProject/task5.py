import pandas as pd
import matplotlib.pyplot as plt

# ================= SAMPLE DATA =================
data = {
    "Scraping Date": [
        "2026-02-01",
        "2026-02-01",
        "2026-02-02",
        "2026-02-02",
        "2026-02-03",
        "2026-02-03"
    ],
    "Discount": [40, 50, 35, 45, 60, 55]
}

df = pd.DataFrame(data)

# ================= DATA PREPARATION =================
# Convert to datetime
df["Scraping Date"] = pd.to_datetime(df["Scraping Date"])

# Calculate average discount per date
avg_discount = df.groupby("Scraping Date")["Discount"].mean().reset_index()

# ================= LINE CHART =================
plt.figure()
plt.plot(avg_discount["Scraping Date"], avg_discount["Discount"], marker='o')

plt.xlabel("Scraping Date")
plt.ylabel("Average Discount (%)")
plt.title("Average Discount Trend Over Time")

plt.xticks(rotation=45)

plt.show()