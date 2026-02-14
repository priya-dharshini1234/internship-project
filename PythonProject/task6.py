import tkinter as tk
from tkinter import ttk

def create_kpi_table():
    # ================= KPI VALUES =================
    average_price = 950
    average_discount = 40
    average_rating = 3.8

    # ================= INTERPRETATION LOGIC =================
    if average_discount >= 40 and average_rating < 4:
        business_insight = "High discount but moderate rating. Improve product quality."
    elif average_rating >= 4.2:
        business_insight = "Strong satisfaction. Maintain pricing strategy."
    else:
        business_insight = "Moderate performance. Optimize discount & experience."

    # ================= CREATE WINDOW =================
    root = tk.Tk()
    root.title("E-Commerce KPI Summary")
    root.geometry("750x300")
    root.resizable(False, False)

    # ================= CREATE TABLE =================
    columns = ("Metric", "Value")
    table = ttk.Treeview(root, columns=columns, show="headings", height=4)

    # Headings
    table.heading("Metric", text="Metric")
    table.heading("Value", text="Value")

    # Column Width
    table.column("Metric", width=250, anchor="center")
    table.column("Value", width=480, anchor="center")

    # Insert Data
    table.insert("", "end", values=("Average Price", f"₹{average_price}"))
    table.insert("", "end", values=("Average Discount", f"{average_discount}%"))
    table.insert("", "end", values=("Average Rating", f"{average_rating} ⭐"))
    table.insert("", "end", values=("Business Insight", business_insight))

    table.pack(pady=20)

    root.mainloop()


# Run the function
if __name__ == "__main__":
    create_kpi_table()