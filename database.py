# База данных - хранилище ващих данных











# import sqlite3 

# conn = sqlite3.connect('my_database.db')
# cursor = conn.cursor()


# cursor.execute('''
# CREATE TABLE IF NOT EXISTS users (
#     id INTEGER PRIMARY KEY,
#     name TEXT NOT NULL,
#     age INTEGER NOT NULL
# )
# ''')

# conn.commit()


# cursor.execute('''
# INSERT INTO users (name,age) VALUES (?,?)''', ('RAMIS',18))
# conn.commit()

# cursor.execute('SELECT * FROM users')
# users = cursor.fetchall()

# for user in users:
#     print(user)

# cursor.execute('''UPDATE users SET age = ? WHERE name = ?''', (18, 'RAMIS'))
# conn.commit()

# cursor.execute('SELECT * FROM users')
# users = cursor.fetchall()

# for user in users:
#     print(user)


# cursor.execute






















# БД: Создать файл collection.db и таблицу items (поля: id, title, description, name).
# CRUD:
# C: Добавить 2 любые записи в базу.
# R: Вывести все записи из базы в консоль.
# U: Изменить название одной из записей по её id.
# D: Удалить одну запись по её id.



import sqlite3

conn = sqlite3.connect('collection.db')
cursor = conn.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    name TEXT NOT NULL
)
''')


cursor.execute("INSERT INTO items (title, description, name) VALUES (?, ?, ?)",
               ("Книга", "Интересная книга", "Item1"))

cursor.execute("INSERT INTO items (title, description, name) VALUES (?, ?, ?)",
               ("Телефон", "Смартфон", "Item2"))

conn.commit()


print("Все записи:")
cursor.execute("SELECT * FROM items")
rows = cursor.fetchall()

for row in rows:
    print(row)


cursor.execute("UPDATE items SET title = ? WHERE id = ?",
               ("Обновлённая книга", 1))

conn.commit()

print("\nПосле обновления:")
cursor.execute("SELECT * FROM items")
for row in cursor.fetchall():
    print(row)


cursor.execute("DELETE FROM items WHERE id = ?", (2,))
conn.commit()

print("\nПосле удаления:")
cursor.execute("SELECT * FROM items")
for row in cursor.fetchall():
    print(row)


conn.close()