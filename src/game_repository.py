from database import connect

def add_game(title, genre, platform, release_year, rating, status):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO games (title, genre, platform, release_year, rating, status)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (title, genre, platform, release_year, rating, status))

    conn.commit()
    cur.close()
    conn.close()


def list_games():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM games ORDER BY rating DESC")
    rows = cur.fetchall()

    cur.close()
    conn.close()
    return rows


def update_status(game_id, new_status):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "UPDATE games SET status = %s WHERE id = %s",
        (new_status, game_id)
    )

    conn.commit()
    cur.close()
    conn.close()


def delete_game(game_id):
    conn = connect()
    cur = conn.cursor()
    
    cur.execute(
        "DELETE FROM games WHERE id = %s",
        (game_id,)
    )

    conn.commit()
    cur.close()
    conn.close()


def best_rated_game():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        SELECT title, rating FROM games
        ORDER BY rating DESC
        LIMIT 1
    """)
    
    result = cur.fetchone()

    cur.close()
    conn.close()
    return result
