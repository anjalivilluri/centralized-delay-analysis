import pandas as pd
import sqlite3

# Read Excel File
df = pd.read_excel("excel/master_data.xlsx")

# Connect Database
conn = sqlite3.connect("steelplant.db")

# Store Data Into Database
df.to_sql("equipment_master", conn, if_exists="append", index=False)

# Close Database
conn.close()

print("Excel Data Imported Successfully")