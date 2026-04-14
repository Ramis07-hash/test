import sqlite3

# -----------------------
# Подключение к БД
# -----------------------
def get_connection():
    return sqlite3.connect("database.db")


# -----------------------
# Создание таблиц
# -----------------------
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Таблица users
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        age INTEGER
    )
    """)

    # Таблица posts
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        content TEXT,
        user_id INTEGER,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()


# -----------------------
# CRUD USERS
# -----------------------

# CREATE
def create_user(name, email, age):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            (name, email, age)
        )
        conn.commit()
        print("User created")
    except sqlite3.IntegrityError:
        print("Error: Email must be unique")

    conn.close()


# READ (all)
def get_users():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()
    return users


# READ (one)
def get_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    conn.close()
    return user


# UPDATE
def update_user(user_id, name, email, age):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE users
    SET name = ?, email = ?, age = ?
    WHERE id = ?
    """, (name, email, age, user_id))

    conn.commit()
    conn.close()
    print("User updated")


# DELETE
def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()

    conn.close()
    print("User deleted")


# -----------------------
# POSTS
# -----------------------

# CREATE
def create_post(title, content, user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO posts (title, content, user_id)
    VALUES (?, ?, ?)
    """, (title, content, user_id))

    conn.commit()
    conn.close()
    print("Post created")


# READ posts by user
def get_posts_by_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM posts WHERE user_id = ?
    """, (user_id,))

    posts = cursor.fetchall()
    conn.close()
    return posts


# -----------------------
# ТЕСТ
# -----------------------

if __name__ == "__main__":
    create_tables()

    # CREATE users
    create_user("Alex", "alex@gmail.com", 20)
    create_user("Bob", "bob@gmail.com", 25)

    # READ all
    print("ALL USERS:", get_users())

    # UPDATE
    update_user(1, "Alex Updated", "alex2@gmail.com", 21)

    # READ one
    print("USER 1:", get_user(1))

    # DELETE
    delete_user(2)

    print("AFTER DELETE:", get_users())

    # POSTS
    create_post("First Post", "Hello World", 1)
    create_post("Second Post", "Python is cool", 1)

    print("POSTS BY USER 1:", get_posts_by_user(1))