'''import sqlite3
order = sqlite3.connect('orders.db')
delivery = order.cursor()
delivery.execute("CREATE TABLE IF NOT EXISTS FLIPKART(ord_id number,prod_name varchar(50),price number)")
delivery.execute("INSERT INTO FLIPKART VALUES(120,'IPhone 17',150000)")
delivery.execute("INSERT INTO FLIPKART VALUES(130,'Samsung s25',250000)")
delivery.execute("INSERT INTO FLIPKART VALUES(140,'Poco m4-5g',25000)")
delivery.execute("INSERT INTO FLIPKART VALUES(150,'Blutooth ',2000)")
delivery.execute("INSERT INTO FLIPKART VALUES(160,'Toy',20000)")
delivery.execute("INSERT INTO FLIPKART VALUES(170,'Sofa cover',200)")
order.commit()

# placed = delivery.execute("SELECT * FROM FLIPKART")
# print(placed)
# print(list(placed))
# print(tuple(placed))
# print(placed.fetchall())
# print(placed.fetchmany(3))
# print(placed.fetchone())

# person =delivery.execute("SELECT prod_name FROM FLIPKART")
# print(person)
# print(person.fetchall())

# order_deliver = delivery.execute("SELECT prod_name FROM FLIPKART WHERE price<=20000")
# print(list(order_deliver))
'''