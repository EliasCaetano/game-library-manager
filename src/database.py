import psycopg2

def connect():
    return psycopg2.connect(
        host="localhost",
        database="game_library",
        user="postgres",
        password="your_password"
    )
