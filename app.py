import os
import uuid
from functools import wraps
from datetime import datetime

from flask import Flask, render_template, request, jsonify, session
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from dotenv import load_dotenv
import psycopg2
from psycopg2 import OperationalError

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'home'

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set in .env")

PORT = int(os.environ.get("PORT", 5000))
DEBUG = os.environ.get("FLASK_DEBUG", "False").lower() == "true"


class ExamUser(UserMixin):
    def __init__(self, attempt_id, code_id, code):
        self.id = str(attempt_id)
        self.attempt_id = attempt_id
        self.code_id = code_id
        self.code = code


@login_manager.user_loader
def load_user(user_id):
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT ea.id, ea.code_id, ec.code
                FROM exam_attempts ea
                JOIN exam_codes ec ON ea.code_id = ec.id
                WHERE ea.id = %s
            """, (user_id,))
            result = cursor.fetchone()
            conn.close()
            if result:
                return ExamUser(result[0], result[1], result[2])
        return None
    except Exception as e:
        print(f"Error loading user: {e}")
        return None


def get_db_connection():
    try:
        return psycopg2.connect(DATABASE_URL)
    except OperationalError as e:
        print(f"Database connection error: {e}")
        raise


def validate_exam_code(code):
    return len(code) == 6 and code.isalnum()


def handle_db_operation(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        conn = None
        try:
            conn = get_db_connection()
            result = f(conn, *args, **kwargs)
            return result
        except Exception as e:
            if conn:
                conn.rollback()
            print(f"Database operation error: {e}")
            return jsonify({
                "success": False,
                "message": "Server error. Please try again."
            }), 500
        finally:
            if conn:
                conn.close()
    return decorated_function


def require_exam_session(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({
                "success": False,
                "message": "No active exam session"
            }), 401
        return f(*args, **kwargs)
    return decorated_function


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/guide")
def guide():
    return render_template("guide.html")


@app.route("/exam")
def exam():
    if not current_user.is_authenticated:
        return render_template("exam.html", error="Please start a practice session first.")
    return render_template("exam.html", attempt_id=current_user.attempt_id)


@app.route("/result")
def result():
    return render_template("result.html")


@app.route("/review")
@login_required
def review():
    return render_template("review.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/api/verify-code", methods=["POST"])
@handle_db_operation
def verify_code(conn):
    print("=== VERIFY CODE REQUEST ===")
    print("Raw data:", request.get_data(as_text=True))
    print("Content-Type:", request.headers.get('Content-Type'))

    data = request.get_json(silent=True)
    print("Parsed JSON:", data)

    if not data or "code" not in data:
        print("ERROR: No code in data")
        return jsonify({
            "success": False,
            "message": "Exam code is required."
        }), 400

    code = str(data["code"]).strip().upper()
    print(f"Code received: '{code}'")
    print(f"Code length: {len(code)}")
    print(f"Is alphanumeric: {code.isalnum()}")

    if not validate_exam_code(code):
        print("ERROR: Invalid code format")
        return jsonify({
            "success": False,
            "message": "Invalid exam code. Must be 6 alphanumeric characters."
        }), 400

    with conn.cursor() as cursor:
        cursor.execute(
            """
            UPDATE exam_codes
            SET used = TRUE,
                used_at = NOW()
            WHERE code = %s
              AND used = FALSE
            RETURNING id, code;
            """,
            (code,)
        )
        claimed_code = cursor.fetchone()

        if not claimed_code:
            conn.rollback()
            print("ERROR: Code not found or already used")
            return jsonify({
                "success": False,
                "message": "Invalid or already used code."
            }), 400

        code_id = claimed_code[0]
        attempt_id = str(uuid.uuid4())
        print(f"Code claimed! code_id: {code_id}, attempt_id: {attempt_id}")

        cursor.execute(
            """
            INSERT INTO exam_attempts (id, code_id, started_at, total_questions, completed)
            VALUES (%s, %s, NOW(), 100, false)
            RETURNING id;
            """,
            (attempt_id, code_id)
        )

        conn.commit()

        user = ExamUser(attempt_id, code_id, code)
        login_user(user)

        print("SUCCESS: User logged in")

        return jsonify({
            "success": True,
            "message": "Code verified successfully.",
            "attempt_id": attempt_id
        })


@app.route("/api/get-questions", methods=["GET"])
@login_required
@require_exam_session
def get_questions():
    try:
        # Check if exam is already completed
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT completed FROM exam_attempts WHERE id = %s",
                (current_user.attempt_id,)
            )
            result = cursor.fetchone()
            conn.close()
            if result and result[0] == True:
                return jsonify({"success": False, "message": "This exam has already been completed"}), 403
    except Exception as e:
        print(f"Error checking exam status: {e}")
    
    try:
        subjects_param = request.args.get('subjects', 'english,mathematics,general_knowledge')
        subjects = [s.strip() for s in subjects_param.split(',')]

        import json
        import os

        all_questions = []
        for subject in subjects:
            file_path = os.path.join('data', f'{subject}.json')
            if os.path.exists(file_path):
                with open(file_path, 'r') as f:
                    questions = json.load(f)
                    subject_names = {
                        'english': 'English Language',
                        'mathematics': 'Mathematics',
                        'general_knowledge': 'General Knowledge'
                    }
                    for q in questions:
                        q['_subjectKey'] = subject
                        q['subject'] = subject_names.get(subject, subject.capitalize())
                    all_questions.extend(questions)
            else:
                print(f"Warning: {file_path} not found")

        if not all_questions:
            return jsonify({"success": False, "message": "No questions found"}), 404

        return jsonify({
            "success": True,
            "questions": all_questions,
            "total": len(all_questions)
        })

    except Exception as e:
        print(f"Error loading questions: {e}")
        return jsonify({"success": False, "message": "Error loading questions"}), 500


@app.route("/api/save-answer", methods=["POST"])
@login_required
@require_exam_session
@handle_db_operation
def save_answer(conn):
    # Check if exam is already completed
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT completed FROM exam_attempts WHERE id = %s",
            (current_user.attempt_id,)
        )
        result = cursor.fetchone()
        if result and result[0] == True:
            return jsonify({"success": False, "message": "This exam has already been completed"}), 403

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "message": "Invalid data"}), 400

    question_number = data.get('question_number')
    selected_answer = data.get('selected_answer')
    is_correct = data.get('is_correct')

    if question_number is None:
        return jsonify({"success": False, "message": "Question number required"}), 400

    with conn.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO exam_answers (attempt_id, question_number, selected_answer, is_correct, answered_at)
            VALUES (%s, %s, %s, %s, NOW())
            ON CONFLICT (attempt_id, question_number)
            DO UPDATE SET selected_answer = EXCLUDED.selected_answer,
                          is_correct = EXCLUDED.is_correct,
                          answered_at = NOW()
            RETURNING id;
            """,
            (current_user.attempt_id, question_number, selected_answer, is_correct)
        )
        conn.commit()

    return jsonify({"success": True, "message": "Answer saved"})


@app.route("/api/get-answers", methods=["GET"])
@login_required
@require_exam_session
@handle_db_operation
def get_answers(conn):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            SELECT question_number, selected_answer, is_correct
            FROM exam_answers
            WHERE attempt_id = %s
            ORDER BY question_number;
            """,
            (current_user.attempt_id,)
        )
        answers = cursor.fetchall()

    result = {}
    for row in answers:
        result[row[0]] = {
            "selected": row[1],
            "is_correct": row[2]
        }

    return jsonify({"success": True, "answers": result})


@app.route("/api/submit-exam", methods=["POST"])
@login_required
@require_exam_session
@handle_db_operation
def submit_exam(conn):
    data = request.get_json(silent=True) or {}
    score = data.get('score', 0)
    total = data.get('total', 100)
    time_used = data.get('time_used', 0)

    with conn.cursor() as cursor:
        cursor.execute(
            """
            UPDATE exam_attempts
            SET submitted_at = NOW(),
                score = %s,
                total_questions = %s,
                completed = true,
                time_used = %s
            WHERE id = %s
            RETURNING id;
            """,
            (score, total, time_used, current_user.attempt_id)
        )
        conn.commit()

    return jsonify({
        "success": True,
        "message": "Exam submitted successfully",
        "score": score,
        "total": total,
        "time_used": time_used
    })


@app.route("/api/get-results", methods=["GET"])
@login_required
@handle_db_operation
def get_results(conn):
    with conn.cursor() as cursor:
        cursor.execute(
            """
            SELECT score, total_questions, submitted_at, time_used
            FROM exam_attempts
            WHERE id = %s AND completed = true
            """,
            (current_user.attempt_id,)
        )
        result = cursor.fetchone()

        if not result:
            return jsonify({"success": False, "message": "No completed exam found"}), 404

        return jsonify({
            "success": True,
            "results": {
                "score": result[0],
                "total": result[1],
                "submitted_at": result[2].isoformat() if result[2] else None,
                "time_used": result[3] or 0
            }
        })


@app.route("/api/clear-session", methods=["POST"])
@login_required
def clear_session():
    logout_user()
    session.clear()
    return jsonify({"success": True, "message": "Session cleared"})


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=DEBUG)
