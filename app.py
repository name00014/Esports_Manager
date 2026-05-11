from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(__file__), 'esports_manager.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DB_PATH):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE Teams (id INTEGER PRIMARY KEY, team_name TEXT NOT NULL, country TEXT NOT NULL)''')
        cursor.execute('''CREATE TABLE Players (id INTEGER PRIMARY KEY, nickname TEXT NOT NULL, real_name TEXT NOT NULL, role TEXT NOT NULL, team_id INTEGER, FOREIGN KEY (team_id) REFERENCES Teams(id))''')
        cursor.execute('''CREATE TABLE Gears (id INTEGER PRIMARY KEY, gear_name TEXT NOT NULL, brand TEXT NOT NULL, type TEXT NOT NULL, player_id INTEGER, FOREIGN KEY (player_id) REFERENCES Players(id))''')
        cursor.execute('''CREATE TABLE Tournaments (id INTEGER PRIMARY KEY, tournament_name TEXT NOT NULL, prize_pool REAL NOT NULL)''')
        cursor.execute('''CREATE TABLE Match_Results (id INTEGER PRIMARY KEY, team_id INTEGER, tournament_id INTEGER, rank INTEGER NOT NULL, earnings REAL NOT NULL, FOREIGN KEY (team_id) REFERENCES Teams(id), FOREIGN KEY (tournament_id) REFERENCES Tournaments(id))''')
        teams = [('FaZe Clan', 'USA'), ('Cloud9', 'USA'), ('Fnatic', 'Sweden'), ('SK Telecom T1', 'South Korea'), ('Team Liquid', 'USA'), ('G2 Esports', 'Spain'), ('TSM', 'USA'), ('Astralis', 'Denmark'), ('Natus Vincere', 'Ukraine'), ('Virtus.pro', 'Russia')]
        cursor.executemany('INSERT INTO Teams (team_name, country) VALUES (?, ?)', teams)
        players = [('NiKo', 'Nikola Kovač', 'Rifler', 1), ('ropz', 'Robin Kool', 'Rifler', 2), ('KRIMZ', 'Lars Johansson', 'AWPer', 3), ('Faker', 'Lee Sang-hyeok', 'Mid', 4), ('Stewie2K', 'Jake Yip', 'Rifler', 5), ('m0NESY', 'Ilya Osipov', 'Rifler', 6), ('s1mple', 'Oleksandr Kostyliev', 'AWPer', 7), ('device', 'Nicolai Reedtz', 'Rifler', 8), ('Boombl4', 'Kirill Mikhailov', 'Rifler', 9), ('Jame', 'Dzhami Ali', 'Rifler', 10)]
        cursor.executemany('INSERT INTO Players (nickname, real_name, role, team_id) VALUES (?, ?, ?, ?)', players)
        gears = [('Razer DeathAdder V2', 'Razer', 'Mouse', 1), ('Logitech G Pro X', 'Logitech', 'Keyboard', 2), ('SteelSeries Arctis 7', 'SteelSeries', 'Headset', 3), ('BenQ XL2546', 'BenQ', 'Monitor', 4), ('Corsair K57', 'Corsair', 'Keyboard', 5), ('HyperX Cloud II', 'HyperX', 'Headset', 6), ('ASUS ROG Swift', 'ASUS', 'Monitor', 7), ('Razer BlackWidow', 'Razer', 'Keyboard', 8), ('Logitech G305', 'Logitech', 'Mouse', 9), ('SteelSeries Rival 600', 'SteelSeries', 'Mouse', 10)]
        cursor.executemany('INSERT INTO Gears (gear_name, brand, type, player_id) VALUES (?, ?, ?, ?)', gears)
        tournaments = [('PGL Major Stockholm 2021', 1000000.0), ('StarLadder Berlin Major', 1000000.0), ('IEM Cologne', 1000000.0), ('BLAST Premier', 750000.0), ('ESL Pro League', 750000.0), ('DreamHack Masters', 250000.0), ('Flashpoint', 100000.0), ('StarSeries i-League', 300000.0), ('ELEAGUE Major', 1000000.0), ('FACEIT Major', 1000000.0)]
        cursor.executemany('INSERT INTO Tournaments (tournament_name, prize_pool) VALUES (?, ?)', tournaments)
        match_results = [(1, 1, 1, 500000.0), (2, 2, 2, 300000.0), (3, 3, 3, 150000.0), (4, 4, 4, 75000.0), (5, 5, 5, 50000.0), (6, 6, 6, 25000.0), (7, 7, 7, 12500.0), (8, 8, 8, 6250.0), (9, 9, 9, 3125.0), (10, 10, 10, 1562.5)]
        cursor.executemany('INSERT INTO Match_Results (team_id, tournament_id, rank, earnings) VALUES (?, ?, ?, ?)', match_results)
        conn.commit()
        conn.close()

init_db()

@app.route('/')
def index():
    conn = get_db_connection()
    players = conn.execute('SELECT Players.*, Teams.team_name FROM Players JOIN Teams ON Players.team_id = Teams.id').fetchall()
    matches = conn.execute('SELECT Match_Results.*, Teams.team_name, Tournaments.tournament_name FROM Match_Results JOIN Teams ON Match_Results.team_id = Teams.id JOIN Tournaments ON Match_Results.tournament_id = Tournaments.id').fetchall()
    num_teams = conn.execute('SELECT COUNT(*) FROM Teams').fetchone()[0]
    num_players = conn.execute('SELECT COUNT(*) FROM Players').fetchone()[0]
    conn.close()
    return render_template('index.html', page='home', players=players, matches=matches, num_teams=num_teams, num_players=num_players)

@app.route('/teams')
def teams():
    conn = get_db_connection()
    teams = conn.execute('SELECT * FROM Teams').fetchall()
    conn.close()
    return render_template('index.html', page='teams', teams=teams)

@app.route('/add_team', methods=['GET', 'POST'])
def add_team():
    if request.method == 'POST':
        team_name = request.form['team_name']
        country = request.form['country']
        conn = get_db_connection()
        conn.execute('INSERT INTO Teams (team_name, country) VALUES (?, ?)', (team_name, country))
        conn.commit()
        conn.close()
        return redirect(url_for('teams'))
    return render_template('index.html', page='add_team')

@app.route('/edit_team/<int:id>', methods=['GET', 'POST'])
def edit_team(id):
    conn = get_db_connection()
    team = conn.execute('SELECT * FROM Teams WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        team_name = request.form['team_name']
        country = request.form['country']
        conn.execute('UPDATE Teams SET team_name = ?, country = ? WHERE id = ?', (team_name, country, id))
        conn.commit()
        conn.close()
        return redirect(url_for('teams'))
    conn.close()
    return render_template('index.html', page='edit_team', team=team)

@app.route('/delete_team/<int:id>')
def delete_team(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Teams WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('teams'))

@app.route('/players')
def players():
    conn = get_db_connection()
    players = conn.execute('SELECT Players.*, Teams.team_name FROM Players JOIN Teams ON Players.team_id = Teams.id').fetchall()
    conn.close()
    return render_template('index.html', page='players', players=players)

@app.route('/add_player', methods=['GET', 'POST'])
def add_player():
    conn = get_db_connection()
    teams = conn.execute('SELECT * FROM Teams').fetchall()
    if request.method == 'POST':
        nickname = request.form['nickname']
        real_name = request.form['real_name']
        role = request.form['role']
        team_id = request.form['team_id']
        conn.execute('INSERT INTO Players (nickname, real_name, role, team_id) VALUES (?, ?, ?, ?)', (nickname, real_name, role, team_id))
        conn.commit()
        conn.close()
        return redirect(url_for('players'))
    conn.close()
    return render_template('index.html', page='add_player', teams=teams)

@app.route('/edit_player/<int:id>', methods=['GET', 'POST'])
def edit_player(id):
    conn = get_db_connection()
    player = conn.execute('SELECT * FROM Players WHERE id = ?', (id,)).fetchone()
    teams = conn.execute('SELECT * FROM Teams').fetchall()
    if request.method == 'POST':
        nickname = request.form['nickname']
        real_name = request.form['real_name']
        role = request.form['role']
        team_id = request.form['team_id']
        conn.execute('UPDATE Players SET nickname = ?, real_name = ?, role = ?, team_id = ? WHERE id = ?', (nickname, real_name, role, team_id, id))
        conn.commit()
        conn.close()
        return redirect(url_for('players'))
    conn.close()
    return render_template('index.html', page='edit_player', player=player, teams=teams)

@app.route('/delete_player/<int:id>')
def delete_player(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Players WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('players'))

if __name__ == '__main__':
    app.run(debug=True)