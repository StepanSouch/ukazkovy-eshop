import sqlite3

connection = sqlite3.connect('database.db')

with open('schema.sql') as f:
    connection.executescript(f.read())

cur = connection.cursor()

# Vložení startovacích dat
cur.execute("INSERT INTO products (title, description, price, category, image_url) VALUES (?, ?, ?, ?, ?)",
            ('Herní Myš Pro', 'Ergonomická optická myš s vysokým DPI a RGB podsvícením.', 1290.0, 'Elektronika', 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500')
            )

cur.execute("INSERT INTO products (title, description, price, category, image_url) VALUES (?, ?, ?, ?, ?)",
            ('Mechanická Klávesnice', 'Klávesnice s mechanickými spínači pro rychlou odezvu.', 2490.0, 'Elektronika', 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=500')
            )

connection.commit()
connection.close()

print("Databáze úspěšně vytvořena a naplněna!")