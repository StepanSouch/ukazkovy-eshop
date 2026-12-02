import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Hlavní stránka katalogu
@app.route('/')
def index():
    conn = get_db_connection()
    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return render_template('index.html', products=products)

# Admin panel – seznam a přidávání produktů
@app.route('/admin', methods=('GET', 'POST'))
def admin():
    conn = get_db_connection()
    
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        price = request.form['price']
        category = request.form['category']
        image_url = request.form['image_url']

        if title and price:
            conn.execute('INSERT INTO products (title, description, price, category, image_url) VALUES (?, ?, ?, ?, ?)',
                         (title, description, float(price), category, image_url))
            conn.commit()
            conn.close()
            return redirect(url_for('admin'))

    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return render_template('admin.html', products=products)

# Mazání produktu
@app.route('/delete/<int:id>', methods=('POST',))
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM products WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)