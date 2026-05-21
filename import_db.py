import mysql.connector

conn = mysql.connector.connect(
    host="switchyard.proxy.rlwy.net",
    user="root",
    password="gdjsJHvkEAnErWlUOTpfwPesuvBVWWYk",
    database="railway",
    port=25299
)

cursor = conn.cursor()

with open("bibuplant.sql", "r", encoding="utf-8") as file:
    sql = file.read()

for statement in sql.split(";"):
    statement = statement.strip()
    if statement:
        try:
            cursor.execute(statement)
        except:
            pass

conn.commit()
cursor.close()
conn.close()

print("Database berhasil diimport!")