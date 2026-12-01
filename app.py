from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Create database and table
def create_database():
    conn = sqlite3.connect("notes.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Display webpage
@app.route("/")
def home():
    return render_template("index.html")

# Save note
@app.route("/save", methods=["POST"])
def save_note():
    data = request.get_json()
    note = data.get("content", "").strip()

    if not note:
        return jsonify({"message": "Note cannot be empty"}), 400

    conn = sqlite3.connect("notes.db")
    conn.execute("INSERT INTO notes (content) VALUES (?)", (note,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully!"})

# Retrieve notes
@app.route("/notes", methods=["GET"])
def get_notes():
    conn = sqlite3.connect("notes.db")
    rows = conn.execute(
        "SELECT id, content FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()

    notes = [{"id": row[0], "content": row[1]} for row in rows]
    return jsonify(notes)

if __name__ == "__main__":
    create_database()
    app.run(debug=True)