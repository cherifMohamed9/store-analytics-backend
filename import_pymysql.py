import pymysql
connection=pymysql.connect(
    host='localhost',
    user='root',
    password='',
    database='store_analytics'
)
print('connection established to MySQL server successfully!')
bulk_customers = [
    ('Liam', 'liam@analytics.com', 'Ireland'),
    ('Sophia', 'sophia@analytics.com', 'Germany'),
    ('Amara', 'amara@analytics.com', 'Nigeria'),
    ('Hiro', 'hiro@analytics.com', 'Japan'),
    ('Mateo', 'mateo@analytics.com', 'Mexico')
]
try:
    with connection.cursor() as cursor:
        sql_query="insert into customers (first_name, email, country) values (%s, %s, %s)"
        cursor.executemany(sql_query, bulk_customers)
        connection.commit()
        print(f"{cursor.rowcount} records inserted successfully into the customers table!")
except Exception as error:
    print(f"critical error occured {error} ! rolling back to the previuos state...")  
    connection.rollback()  
finally:
    connection.close()