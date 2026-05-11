import sqlite3

# Connect to SQLite database
conn = sqlite3.connect('esports_manager.db')
cursor = conn.cursor()

# Create Teams table
# Data Types: id (INTEGER PRIMARY KEY), team_name (TEXT), country (TEXT)
cursor.execute('''
CREATE TABLE Teams (
    id INTEGER PRIMARY KEY,
    team_name TEXT NOT NULL,
    country TEXT NOT NULL
)
''')

# Create Players table
# Data Types: id (INTEGER PRIMARY KEY), nickname (TEXT), real_name (TEXT), role (TEXT), team_id (INTEGER FK)
cursor.execute('''
CREATE TABLE Players (
    id INTEGER PRIMARY KEY,
    nickname TEXT NOT NULL,
    real_name TEXT NOT NULL,
    role TEXT NOT NULL,
    team_id INTEGER,
    FOREIGN KEY (team_id) REFERENCES Teams(id)
)
''')

# Create Gears table
# Data Types: id (INTEGER PRIMARY KEY), gear_name (TEXT), brand (TEXT), type (TEXT), player_id (INTEGER FK)
cursor.execute('''
CREATE TABLE Gears (
    id INTEGER PRIMARY KEY,
    gear_name TEXT NOT NULL,
    brand TEXT NOT NULL,
    type TEXT NOT NULL,
    player_id INTEGER,
    FOREIGN KEY (player_id) REFERENCES Players(id)
)
''')

# Create Tournaments table
# Data Types: id (INTEGER PRIMARY KEY), tournament_name (TEXT), prize_pool (REAL)
cursor.execute('''
CREATE TABLE Tournaments (
    id INTEGER PRIMARY KEY,
    tournament_name TEXT NOT NULL,
    prize_pool REAL NOT NULL
)
''')

# Create Match_Results table
# Data Types: id (INTEGER PRIMARY KEY), team_id (INTEGER FK), tournament_id (INTEGER FK), rank (INTEGER), earnings (REAL)
cursor.execute('''
CREATE TABLE Match_Results (
    id INTEGER PRIMARY KEY,
    team_id INTEGER,
    tournament_id INTEGER,
    rank INTEGER NOT NULL,
    earnings REAL NOT NULL,
    FOREIGN KEY (team_id) REFERENCES Teams(id),
    FOREIGN KEY (tournament_id) REFERENCES Tournaments(id)
)
''')

# Insert mock data for Teams
teams = [
    ('FaZe Clan', 'USA'),
    ('Cloud9', 'USA'),
    ('Fnatic', 'Sweden'),
    ('SK Telecom T1', 'South Korea'),
    ('Team Liquid', 'USA'),
    ('G2 Esports', 'Spain'),
    ('TSM', 'USA'),
    ('Astralis', 'Denmark'),
    ('Natus Vincere', 'Ukraine'),
    ('Virtus.pro', 'Russia')
]
cursor.executemany('INSERT INTO Teams (team_name, country) VALUES (?, ?)', teams)

# Insert mock data for Players
players = [
    ('NiKo', 'Nikola Kovač', 'Rifler', 1),
    ('ropz', 'Robin Kool', 'Rifler', 2),
    ('KRIMZ', 'Lars Johansson', 'AWPer', 3),
    ('Faker', 'Lee Sang-hyeok', 'Mid', 4),
    ('Stewie2K', 'Jake Yip', 'Rifler', 5),
    ('m0NESY', 'Ilya Osipov', 'Rifler', 6),
    ('s1mple', 'Oleksandr Kostyliev', 'AWPer', 7),
    ('device', 'Nicolai Reedtz', 'Rifler', 8),
    ('Boombl4', 'Kirill Mikhailov', 'Rifler', 9),
    ('Jame', 'Dzhami Ali', 'Rifler', 10)
]
cursor.executemany('INSERT INTO Players (nickname, real_name, role, team_id) VALUES (?, ?, ?, ?)', players)

# Insert mock data for Gears
gears = [
    ('Razer DeathAdder V2', 'Razer', 'Mouse', 1),
    ('Logitech G Pro X', 'Logitech', 'Keyboard', 2),
    ('SteelSeries Arctis 7', 'SteelSeries', 'Headset', 3),
    ('BenQ XL2546', 'BenQ', 'Monitor', 4),
    ('Corsair K57', 'Corsair', 'Keyboard', 5),
    ('HyperX Cloud II', 'HyperX', 'Headset', 6),
    ('ASUS ROG Swift', 'ASUS', 'Monitor', 7),
    ('Razer BlackWidow', 'Razer', 'Keyboard', 8),
    ('Logitech G305', 'Logitech', 'Mouse', 9),
    ('SteelSeries Rival 600', 'SteelSeries', 'Mouse', 10)
]
cursor.executemany('INSERT INTO Gears (gear_name, brand, type, player_id) VALUES (?, ?, ?, ?)', gears)

# Insert mock data for Tournaments
tournaments = [
    ('PGL Major Stockholm 2021', 1000000.0),
    ('StarLadder Berlin Major', 1000000.0),
    ('IEM Cologne', 1000000.0),
    ('BLAST Premier', 750000.0),
    ('ESL Pro League', 750000.0),
    ('DreamHack Masters', 250000.0),
    ('Flashpoint', 100000.0),
    ('StarSeries i-League', 300000.0),
    ('ELEAGUE Major', 1000000.0),
    ('FACEIT Major', 1000000.0)
]
cursor.executemany('INSERT INTO Tournaments (tournament_name, prize_pool) VALUES (?, ?)', tournaments)

# Insert mock data for Match_Results
match_results = [
    (1, 1, 1, 500000.0),
    (2, 2, 2, 300000.0),
    (3, 3, 3, 150000.0),
    (4, 4, 4, 75000.0),
    (5, 5, 5, 50000.0),
    (6, 6, 6, 25000.0),
    (7, 7, 7, 12500.0),
    (8, 8, 8, 6250.0),
    (9, 9, 9, 3125.0),
    (10, 10, 10, 1562.5)
]
cursor.executemany('INSERT INTO Match_Results (team_id, tournament_id, rank, earnings) VALUES (?, ?, ?, ?)', match_results)

# Commit changes and close connection
conn.commit()
conn.close()

print("Database 'esports_manager.db' created successfully with all tables and mock data!")