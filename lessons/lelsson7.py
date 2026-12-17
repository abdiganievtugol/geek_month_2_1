import sqlite3
connect = sqlite3.connect('store.db')
cursor = connect.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price INTEGER NOT NULL,
        quantity INTEGER NOT NULL
        )  
'''
)
connect.commit()

def create_product(name, price, quantity):
    cursor.execute(
        'INSERT INTO products(name,price,quantity) VALUES(?,?,?)',
        (name,price,quantity)
    )
    connect.commit()
    print("Product created!!!")
create_product("Iphon",100000000,1)
create_product("Samsung",100,10000)
create_product("Nokia",1,1000000)



def get_products():
    cursor.execute('SELECT * FROM products')
    data = cursor.fetchall()
    for i in data:
        print(i[0],i[1],i[2])
get_products()

def upate_product(price,id):
    cursor.execute(
        'UPDATE products SET price=? WHERE ID=?',
        (price,id)
    )
    connect.commit()
    print("Product updated!!!")
upate_product(100000000,1)

def delete_product(id):
    cursor.execute(
        'DELETE FROM products WHERE ID=?',
        (id,)
    )
    connect.commit()
    print("Product deleted!!!")
delete_product(3)