import sqlite3

conn = sqlite3.connect("FruitBasket.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Fruits (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT,
    Color TEXT
)
""")

fruits = [
    ("Яблуко", "Червоне"),
    ("Банан", "Жовтий"),
    ("Апельсин", "Помаранчевий")
]
cursor.executemany("INSERT INTO Fruits (Name, Color) VALUES (?, ?)", fruits)
conn.commit()

cursor.execute("UPDATE Fruits SET Color = ? WHERE Name = ?", ("Зелене", "Яблуко"))
conn.commit()

cursor.execute("SELECT * FROM Fruits WHERE Color = ?", ("Жовтий",))
yellow_fruits = cursor.fetchall()
print("Фрукти жовтого кольору:")
for fruit in yellow_fruits:
    print(fruit)

cursor.execute("SELECT * FROM Fruits")
all_fruits = cursor.fetchall()
print("\nВсі фрукти:")
for fruit in all_fruits:
    print(fruit)

conn.close()
