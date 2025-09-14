import psycopg2

conn = psycopg2.connect(
    dbname="sicario",
    user="postgres",
    password="12345678",
    host="localhost",
    port="5432"
)
print("Connected successfully!")
