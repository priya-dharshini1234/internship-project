import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Create sample dataset
np.random.seed(42)
price = np.random.uniform(100, 5000, 100)        # Price between ₹100 and ₹5000
discount = np.random.uniform(5, 70, 100)         # Discount between 5% and 70%

data = pd.DataFrame({
    "Price": price,
    "Discount": discount
})

# Create Scatter Plot
plt.figure()
plt.scatter(data["Price"], data["Discount"])

plt.xlabel("Price (₹)")
plt.ylabel("Discount (%)")
plt.title("Scatter Plot: Price vs Discount")

plt.show()