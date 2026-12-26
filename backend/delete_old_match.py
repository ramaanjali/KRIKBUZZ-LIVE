import sqlite3

conn = sqlite3.connect("krikbuzz.db")
cursor = conn.cursor()

# Find old India vs Australia match
cursor.execute("""
    SELECT id, team_a, team_b
    FROM matches
    WHERE LOWER(team_a) = 'india'
    AND LOWER(team_b) = 'australia'
""")

matches = cursor.fetchall()

if matches:
    for match in matches:
        match_id = match[0]

        cursor.execute(
            "DELETE FROM balls WHERE match_id = ?",
            (match_id,)
        )

        cursor.execute(
            "DELETE FROM matches WHERE id = ?",
            (match_id,)
        )

    conn.commit()
    print("Old India vs Australia match deleted!")

else:
    print("India vs Australia match not found.")

conn.close()