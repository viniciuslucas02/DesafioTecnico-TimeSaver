import sqlite3
from werkzeug.security import generate_password_hash

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')

    username = 'admin'
    password = 'senha123'
    
    hashed_pw = generate_password_hash(password)

    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user_exists = cursor.fetchone()

    if not user_exists:
        cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, hashed_pw))
        print(f"Sucesso: Usuário '{username}' criado com a senha '{password}'.")
    else:
        print(f"Aviso: O usuário '{username}' já existe no banco de dados.")

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()