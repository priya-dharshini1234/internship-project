import pandas as pd

# ================== SAMPLE DATA ==================
data = {
    "Product Name": ["Laptop A", "Laptop B", "Laptop C", "Laptop D", "Laptop E"],
    "Price": [55000, 72000, 40000, 90000, 65000],
    "Discount": [55, 8, 25, 60, 5],   # percentage
    "Rating": [4.2, 2.8, 3.5, 2.5, 4.8]
}

df = pd.DataFrame(data)

# ================== SAVE TO EXCEL WITH CONDITIONAL FORMATTING ==================
output_file = "Formatted_Product_Table.xlsx"

with pd.ExcelWriter(output_file, engine="xlsxwriter") as writer:
    df.to_excel(writer, index=False, sheet_name="Products")

    workbook = writer.book
    worksheet = writer.sheets["Products"]

    # Adjust column width
    worksheet.set_column("A:A", 18)
    worksheet.set_column("B:D", 15)

    # Get row count
    row_count = len(df)

    # Define formats
    green_format = workbook.add_format({"bg_color": "#008000"})
    red_format = workbook.add_format({"bg_color": "#FF0000"})
    orange_format = workbook.add_format({"bg_color": "#FFA500"})

    # ---------------- Discount Formatting ----------------
    worksheet.conditional_format(
        f"C2:C{row_count+1}",
        {
            "type": "cell",
            "criteria": ">",
            "value": 50,
            "format": green_format,
        }
    )

    worksheet.conditional_format(
        f"C2:C{row_count+1}",
        {
            "type": "cell",
            "criteria": "<",
            "value": 10,
            "format": red_format,
        }
    )

    # ---------------- Rating Formatting ----------------
    worksheet.conditional_format(
        f"D2:D{row_count+1}",
        {
            "type": "cell",
            "criteria": "<",
            "value": 3,
            "format": orange_format,
        }
    )

print("Excel file created successfully with conditional formatting ✅")
