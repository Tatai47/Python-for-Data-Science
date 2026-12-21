import mysql.connector as msql
import pandas as pd

# Step 1: Connect to MySQL Database
connection = msql.connect(
    host="localhost",
    user="root",
    password="root",
    database="bads_placement_backup_demo"
)

print("MySQL Database Connected Successfully!")

# Step 2: Fetch data from MySQL
query = "SELECT * FROM students"

# Step 3: Store data in Pandas DataFrame
df = pd.read_sql(query, connection)

# Step 4: Display DataFrame
print("\nMySQL Data in Pandas DataFrame:")
print(df)

# Step 5: Export DataFrame to CSV
df.to_csv("city.csv", index=False)

print("\nData exported successfully to city.csv!")

# Step 6: Close MySQL Connection
connection.close()

print("MySQL Connection Closed.")
