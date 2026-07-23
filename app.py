import sqlite3
import requests
import logging
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import check_password_hash

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)
app.secret_key = 'chave_secreta_para_o_desafio'

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row 
    return conn


@app.route('/api/agendamentos', methods=['GET'])
def mock_api():
    agendamentos = [
        {"paciente": "Carlos Silva", "cpf": "111.222.333-44", "medico": "Dra. Ana", "especialidade": "Cardiologia", "data": "2026-07-25", "horario": "10:00", "convenio": "Unimed", "status": "Confirmado"},
        {"paciente": "Maria Oliveira", "cpf": "555.666.777-88", "medico": "Dr. Pedro", "especialidade": "Dermatologia", "data": "2026-07-26", "horario": "14:30", "convenio": "Amil", "status": "Pendente"},
        {"paciente": "João Souza", "cpf": "999.888.777-66", "medico": "Dra. Ana", "especialidade": "Cardiologia", "data": "2026-07-27", "horario": "09:00", "convenio": "Particular", "status": "Cancelado"}
    ]
    return jsonify(agendamentos)


@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('agenda'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        try:
            conn = get_db_connection()
            user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
            conn.close()
        except Exception as e:
            logging.error(f"Erro de conexão com o banco de dados: {e}")
            flash("Erro interno ao acessar o banco de dados. Tente novamente mais tarde.")
            return render_template('login.html')

        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            logging.info(f"Usuário {username} fez login com sucesso.")
            return redirect(url_for('agenda'))
        else:
            logging.warning(f"Tentativa de login falha para o usuário: {username}")
            flash("Usuário ou senha inválidos.") 
    
    return render_template('login.html')

@app.route('/agenda', methods=['GET'])
def agenda():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    api_url = request.host_url + 'api/agendamentos'
    agendamentos = []
    erro_api = None

    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status() 
        
        dados = response.json()
        
        if not dados:
            logging.warning("API retornou uma lista vazia de agendamentos.")
        else:
            agendamentos = dados

    except requests.exceptions.RequestException as e:
        logging.error(f"Falha ao buscar agendamentos na API: {e}")
        erro_api = "Não foi possível carregar os agendamentos no momento. Nossa equipe já foi notificada."

    return render_template('agenda.html', agendamentos=agendamentos, erro_api=erro_api)

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')