import pymysql
connection=pymysql.connect(
    host='localhost',
    user='root',
    password='',
    database='store_analytics'
)
print("connection to mysql estabilished successfully")

try:
    with connection.cursor() as cursor:
        sql_query="""
        select c.first_name, sum(o.quantity*p.price) as total_spent
        from customers c join orders o on c.customer_id=o.customer_id join products p on o.product_id=o.product_id
        group by c.customer_id, c.first_name
        order by total_spent desc;
        """
        cursor.execute(sql_query)
        results= cursor.fetchall()
        
        print("\ncustomer spending data retrieved successfully")
        print("-" * 50)
        print("\tcustomer spending data:")
        print("-" * 50)
        print(f"{'customer': ^20} | {'total spent': ^20}")
        for row in results:
            print(f"{row[0]: ^20} | {row[1]: ^20,.2f}")
except Exception as error:
    print(f"error executng query! {error}")
    
finally:
        connection.close()
        print("connection to mysql closed successfully")
        