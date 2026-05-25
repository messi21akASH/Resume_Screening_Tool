import sqlite3

def create_database():
    conn = sqlite3.connect("resume_screening.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS screening_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT,
            extracted_skills TEXT,
            matched_skills TEXT,
            missing_skills TEXT,
            match_score REAL
        )
    """)

    conn.commit()
    conn.close()


def insert_result(file_name, extracted_skills, matched_skills, missing_skills, match_score):
    conn = sqlite3.connect("resume_screening.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO screening_results 
        (file_name, extracted_skills, matched_skills, missing_skills, match_score)
        VALUES (?, ?, ?, ?, ?)
    """, (
        file_name,
        ", ".join(extracted_skills),
        ", ".join(matched_skills),
        ", ".join(missing_skills),
        match_score
    ))

    conn.commit()
    conn.close()


def fetch_results():
    conn = sqlite3.connect("resume_screening.db")
    cursor = conn.cursor()

    cursor.execute("SELECT file_name, extracted_skills, matched_skills, missing_skills, match_score FROM screening_results")
    rows = cursor.fetchall()

    conn.close()
    return rows


def clear_results():
    conn = sqlite3.connect("resume_screening.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM screening_results")

    conn.commit()
    conn.close()