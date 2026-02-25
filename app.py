from flask import Flask
import psycopg2
import os

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host='db',
        database=os.getenv('POSTGRES_DB', 'notes'),
        user=os.getenv('POSTGRES_USER', 'postgres'),
        password=os.getenv('POSTGRES_PASSWORD', '123')
    )

@app.route('/add/<text>')
def add(text):
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT INTO notes (text) VALUES (%s)', (text,))
    conn.commit()
    return f'Добавлено: {text}'

@app.route('/count')
def count():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM notes')
    return f'Всего заметок: {cur.fetchone()[0]}'

@app.route('/list')
def list_notes():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT text FROM notes')
    notes = cur.fetchall()
    return '\n'.join([n[0] for n in notes]) if notes else 'Пусто'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)