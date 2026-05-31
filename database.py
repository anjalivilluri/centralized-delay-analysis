import mysql.connector
import pandas as pd

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="rootanjali123",
    database="steel_plant"
)

cursor = conn.cursor()

print("Connected Successfully")

# Read Excel File
df = pd.read_excel("excel/master_data.xlsx")

print(df.head())

# Insert data
for index, row in df.iterrows():

    sql = """
    INSERT INTO eqpt_master
    (shop_code, shop_desc, eqpt_code, sub_eqpt_code)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        str(row["SHOP_CODE"]),
        str(row["SHOP_DESC"]),
        str(row["EQPT_CODE"]),
        str(row["SUB_EQPT_CODE"])
    )

    cursor.execute(sql, values)

conn.commit()

print("Data Inserted Successfully")

cursor.close()
conn.close()