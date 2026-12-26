import pandas as pd

# 1. Load the Excel file
df = pd.read_excel("Data set 2.xlsx")

# 2. Force Pandas to show ALL rows and columns
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)  # Prevents line wrapping lines across rows

# 3. Print to the VS Code terminal
print(df)
