# import sqlite3

# conn = sqlite3.connect("test.db")
# cursor = conn.cursor()

# cursor.execute("""
#                CREATE TABLE IF NOT EXISTS users (
#                    id INTEGER PRIMARY KEY,
#                    name TEXT,
#                    email TEXT
#                )
# """)

# cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", 
# ("Alice", "alice@example.com"))

# conn.commit()
# conn.close()                      




import sqlite3

def get_connection():
    return sqlite3.connect("app.db")

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER DEFAULT 0    
        )
    """)

    conn.commit()
    conn.close()


# вставить данные - INSERT
def create_product(name : str, price : float, stock : int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO products (name, price, stock)
        VALUES (?,?,?)
    """, (name, price, stock))

    conn.commit()
    conn.close()

# получить = SELECT
def get_product():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, name, price, stock 
        FROM products
    """)

    products = cur.fetchall()
    conn.close()

    return products

# обновить UPDATE
def update_produt(product_id : int, name : str, price : float, stock : int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE products 
        SET name = ?, price = ?, stock =? 
        WHERE id = ?
    """, (name, price, stock, product_id))

    conn.commit()
    conn.close()

# удалить DELETE
def delete_product(product_id : int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM products 
        WHERE id = ?
    """, (product_id, ))

    conn.commit()
    conn.close()

init_db()

create_product("Hp Pavilion", 1200, 10)
create_product("MacBook Pro", 2500, 5)

print(get_product())

update_produt(1, "Lenova", 1500, 8)
print(get_product())

delete_product(1)  


