import sqlite3
from datetime import datetime

class WeatherDatabase:
    def __init__(self, db_name="weather_intelligence.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS analytics_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                temperature REAL,
                humidity INTEGER,
                wind_speed REAL,
                description TEXT,
                timestamp TEXT
            )
        ''')
        self.conn.commit()

    def log_search(self, city, temp, humidity, wind, desc):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute('''
            INSERT INTO analytics_logs (city, temperature, humidity, wind_speed, description, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (city.title(), temp, humidity, wind, desc, timestamp))
        self.conn.commit()

    def get_recent_searches(self, limit=4):
        self.cursor.execute('''
            SELECT city, temperature, description, timestamp 
            FROM analytics_logs 
            ORDER BY id DESC 
            LIMIT ?
        ''', (limit,))
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()