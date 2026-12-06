"""
database.py
SQLite persistence layer for the AI-Powered Knowledge Gap Detection System.
Automatically creates tables and safely migrates older schemas if an earlier
database file already exists.
"""

import sqlite3
from datetime import datetime

DB_PATH = "learning_system.db"


def get_connection():
    """Open a connection to the local SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _ensure_column(cursor, table_name, column_name, column_def):
    """Add a missing column safely if an older database already exists."""
    cursor.execute(f"PRAGMA table_info({table_name})")
    existing_cols = {row["name"] for row in cursor.fetchall()}
    if column_name not in existing_cols:
        cursor.execute(
            f"ALTER TABLE {table_name} ADD COLUMN {column_name} {column_def}"
        )


def init_db():
    """Create SQLite tables and apply safe column migrations automatically."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            subject TEXT NOT NULL DEFAULT 'Python Programming',
            quiz_type TEXT NOT NULL,
            focus_concept TEXT,
            score INTEGER NOT NULL,
            total_questions INTEGER NOT NULL,
            percentage REAL NOT NULL,
            weakest_concept TEXT,
            created_at TEXT NOT NULL
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS question_responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            attempt_id INTEGER NOT NULL,
            student_name TEXT NOT NULL,
            subject TEXT NOT NULL DEFAULT 'Python Programming',
            concept TEXT NOT NULL,
            difficulty TEXT NOT NULL DEFAULT 'Medium',
            is_correct INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (attempt_id) REFERENCES quiz_attempts (id)
        )
        """
    )

    # Safe backward-compatible migrations for any existing database
    _ensure_column(
        cursor, "quiz_attempts", "subject", "TEXT NOT NULL DEFAULT 'Python Programming'"
    )
    _ensure_column(
        cursor,
        "question_responses",
        "subject",
        "TEXT NOT NULL DEFAULT 'Python Programming'",
    )
    _ensure_column(
        cursor, "question_responses", "difficulty", "TEXT NOT NULL DEFAULT 'Medium'"
    )

    conn.commit()
    conn.close()


def save_quiz_attempt(
    student_name,
    score,
    total_questions,
    question_results,
    subject="Python Programming",
    quiz_type="assessment",
    focus_concept=None,
):
    """
    Save a completed assessment or practice session and its per-question outcomes.

    question_results: list of dicts with keys:
      subject (optional), concept, difficulty (optional), is_correct
    """
    if total_questions <= 0:
        return None

    clean_name = student_name.strip() or "Student"
    percentage = round((score / total_questions) * 100, 1)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Normalize tuples or dicts into uniform records
    normalized = []
    for item in question_results:
        if isinstance(item, dict):
            normalized.append(
                {
                    "subject": item.get("subject") or subject,
                    "concept": item["concept"],
                    "difficulty": item.get("difficulty") or "Medium",
                    "is_correct": bool(item["is_correct"]),
                }
            )
        else:
            concept, is_correct = item
            normalized.append(
                {
                    "subject": subject,
                    "concept": concept,
                    "difficulty": "Medium",
                    "is_correct": bool(is_correct),
                }
            )

    # Determine weakest concept in this single attempt
    concept_counts = {}
    for row in normalized:
        c = row["concept"]
        if c not in concept_counts:
            concept_counts[c] = {"correct": 0, "total": 0}
        concept_counts[c]["total"] += 1
        if row["is_correct"]:
            concept_counts[c]["correct"] += 1

    weakest_concept = focus_concept or "N/A"
    if concept_counts:
        weakest_concept = min(
            concept_counts.keys(),
            key=lambda c: concept_counts[c]["correct"] / concept_counts[c]["total"],
        )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO quiz_attempts
            (student_name, subject, quiz_type, focus_concept, score, total_questions, percentage, weakest_concept, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            clean_name,
            subject,
            quiz_type,
            focus_concept,
            score,
            total_questions,
            percentage,
            weakest_concept,
            now_str,
        ),
    )
    attempt_id = cursor.lastrowid

    for row in normalized:
        cursor.execute(
            """
            INSERT INTO question_responses
                (attempt_id, student_name, subject, concept, difficulty, is_correct, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                attempt_id,
                clean_name,
                row["subject"],
                row["concept"],
                row["difficulty"],
                1 if row["is_correct"] else 0,
                now_str,
            ),
        )

    conn.commit()
    conn.close()
    return attempt_id


def get_question_responses(student_name, subject=None):
    """Return all recorded question-level answers for a student in chronological order."""
    clean_name = student_name.strip() or "Student"
    conn = get_connection()
    cursor = conn.cursor()

    if subject and subject != "All Subjects":
        cursor.execute(
            """
            SELECT id, attempt_id, student_name, subject, concept, difficulty, is_correct, created_at
            FROM question_responses
            WHERE LOWER(student_name) = LOWER(?) AND subject = ?
            ORDER BY id ASC
            """,
            (clean_name, subject),
        )
    else:
        cursor.execute(
            """
            SELECT id, attempt_id, student_name, subject, concept, difficulty, is_correct, created_at
            FROM question_responses
            WHERE LOWER(student_name) = LOWER(?)
            ORDER BY id ASC
            """,
            (clean_name,),
        )

    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


def get_quiz_history(student_name, subject=None):
    """Fetch past assessment and practice attempts for a student in chronological order."""
    clean_name = student_name.strip() or "Student"
    conn = get_connection()
    cursor = conn.cursor()

    if subject and subject != "All Subjects":
        cursor.execute(
            """
            SELECT id, student_name, subject, quiz_type, focus_concept, score, total_questions, percentage, weakest_concept, created_at
            FROM quiz_attempts
            WHERE LOWER(student_name) = LOWER(?) AND subject = ?
            ORDER BY id ASC
            """,
            (clean_name, subject),
        )
    else:
        cursor.execute(
            """
            SELECT id, student_name, subject, quiz_type, focus_concept, score, total_questions, percentage, weakest_concept, created_at
            FROM quiz_attempts
            WHERE LOWER(student_name) = LOWER(?)
            ORDER BY id ASC
            """,
            (clean_name,),
        )

    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


def save_question_result(
    student_name,
    subject,
    concept,
    difficulty,
    is_correct,
    attempt_type="practice",
    attempt_id=0,
):
    """Save a single question outcome directly to SQLite."""
    clean_name = student_name.strip() or "Student"
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO question_responses
            (attempt_id, student_name, subject, concept, difficulty, is_correct, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            attempt_id,
            clean_name,
            subject or "Python Programming",
            concept,
            difficulty or "Medium",
            1 if is_correct else 0,
            now_str,
        ),
    )
    row_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return row_id


def get_student_results(student_name, subject=None):
    """Alias for get_question_responses returning chronological student answers."""
    return get_question_responses(student_name, subject=subject)


def get_subject_performance(student_name):
    """Aggregate raw accuracy per subject from SQLite."""
    clean_name = student_name.strip() or "Student"
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT subject, COUNT(*) AS attempted, SUM(is_correct) AS correct
        FROM question_responses
        WHERE LOWER(student_name) = LOWER(?)
        GROUP BY subject
        """,
        (clean_name,),
    )
    rows = cursor.fetchall()
    conn.close()
    results = []
    for row in rows:
        attempted = row["attempted"]
        correct = row["correct"] or 0
        results.append(
            {
                "subject": row["subject"],
                "attempted": attempted,
                "correct": correct,
                "accuracy": round((correct / attempted) * 100, 1) if attempted else 0.0,
            }
        )
    return results


def get_concept_performance(student_name, subject=None):
    """Aggregate raw accuracy per (subject, concept) from SQLite."""
    clean_name = student_name.strip() or "Student"
    conn = get_connection()
    cursor = conn.cursor()
    if subject and subject != "All Subjects":
        cursor.execute(
            """
            SELECT subject, concept, COUNT(*) AS attempted, SUM(is_correct) AS correct
            FROM question_responses
            WHERE LOWER(student_name) = LOWER(?) AND subject = ?
            GROUP BY subject, concept
            """,
            (clean_name, subject),
        )
    else:
        cursor.execute(
            """
            SELECT subject, concept, COUNT(*) AS attempted, SUM(is_correct) AS correct
            FROM question_responses
            WHERE LOWER(student_name) = LOWER(?)
            GROUP BY subject, concept
            """,
            (clean_name,),
        )
    rows = cursor.fetchall()
    conn.close()
    results = []
    for row in rows:
        attempted = row["attempted"]
        correct = row["correct"] or 0
        results.append(
            {
                "subject": row["subject"],
                "concept": row["concept"],
                "attempted": attempted,
                "correct": correct,
                "accuracy": round((correct / attempted) * 100, 1) if attempted else 0.0,
            }
        )
    results.sort(key=lambda item: (item["accuracy"], -item["attempted"]))
    return results


def get_progress_history(student_name, subject=None):
    """Alias for get_quiz_history returning past assessment and practice attempts."""
    return get_quiz_history(student_name, subject=subject)


def reset_student_data(student_name):
    """Remove stored records for a student (used in tests)."""
    clean_name = student_name.strip() or "Student"
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM question_responses WHERE LOWER(student_name) = LOWER(?)",
        (clean_name,),
    )
    cursor.execute(
        "DELETE FROM quiz_attempts WHERE LOWER(student_name) = LOWER(?)",
        (clean_name,),
    )
    conn.commit()
    conn.close()
