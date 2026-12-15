import os
from decimal import Decimal
from datetime import date, datetime
import mysql.connector
from mysql.connector import Error
from flask import Flask, render_template, abort
from dotenv import load_dotenv
from data_config import CATEGORIES, TABLE_DISPLAY_NAMES

load_dotenv("web_interface.env")

app = Flask(__name__)

# Allowlist of all valid MySQL summary tables declared in data_config.py
ALLOWED_TABLES = {
    table
    for cat in CATEGORIES.values()
    for q in cat["questions"]
    for table in q.get("tables", [])
}


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "chicago_crime_db"),
    )


def serialize_value(val):
    if isinstance(val, Decimal):
        return float(val)
    if isinstance(val, (date, datetime)):
        return val.isoformat()
    return val


def fetch_question_tables(table_names):
    results = []
    if not table_names:
        return results

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        for table_name in table_names:
            if table_name not in ALLOWED_TABLES:
                results.append({
                    "table_name": table_name,
                    "columns": [],
                    "rows": [],
                    "error": f"Table '{table_name}' is not registered in data_config.py."
                })
                continue

            try:
                cursor.execute(f"SELECT * FROM `{table_name}` LIMIT 500;")
                columns = [desc[0] for desc in cursor.description]
                raw_rows = cursor.fetchall()
                rows = [
                    [serialize_value(cell) for cell in row]
                    for row in raw_rows
                ]
                results.append({
                    "table_name": table_name,
                    "columns": columns,
                    "rows": rows,
                    "error": None
                })
            except Error as table_err:
                results.append({
                    "table_name": table_name,
                    "columns": [],
                    "rows": [],
                    "error": f"MySQL table not ready or query failed: {table_err.msg}"
                })

        cursor.close()
    except Error as conn_err:
        for table_name in table_names:
            results.append({
                "table_name": table_name,
                "columns": [],
                "rows": [],
                "error": f"Database connection error: {conn_err.msg}"
            })
    finally:
        if conn and conn.is_connected():
            conn.close()

    for item in results:
        item["display_name"] = TABLE_DISPLAY_NAMES.get(
            item["table_name"], item["table_name"].replace("_", " ").title()
        )
    return results


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/categories")
def categories():
    return render_template("categories.html", categories=CATEGORIES)


@app.route("/category/<category_id>")
def category_questions(category_id):
    category = CATEGORIES.get(category_id)
    if not category:
        abort(404)
    return render_template("questions.html", category_id=category_id, category=category)


@app.route("/category/<category_id>/question/<question_id>")
def question_result(category_id, question_id):
    category = CATEGORIES.get(category_id)
    if not category:
        abort(404)
    question = next((q for q in category["questions"] if q["id"] == question_id), None)
    if not question:
        abort(404)

    table_results = fetch_question_tables(question.get("tables", []))

    return render_template(
        "results.html",
        category_id=category_id,
        category=category,
        question=question,
        table_results=table_results,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
