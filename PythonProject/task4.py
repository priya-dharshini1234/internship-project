import pandas as pd
import matplotlib.pyplot as plt

# ================= SAMPLE DATA =================
data = {
    "Discount": [10, 20, 30, 40, 50, 60, 70],
    "Rating": [4.5, 4.2, 4.0, 3.8, 3.5, 3.2, 3.0]
}

df = pd.DataFrame(data)

# ================= CALCULATE CORRELATION =================
correlation = df["Discount"].corr(df["Rating"])

print("Correlation between Discount and Rating:", round(correlation, 3))

# ================= SCATTER PLOT =================
plt.figure()
plt.scatter(df["Discount"], df["Rating"])

plt.xlabel("Discount (%)")
plt.ylabel("Rating")
plt.title("Discount vs Rating Relationship")

plt.show()