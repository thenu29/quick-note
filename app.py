from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database create
conn = sqlite3.connect("notes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    note TEXT
)
""")

conn.commit()
conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        note = request.form["note"]

        conn = sqlite3.connect("notes.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO notes (note) VALUES (?)", (note,))
        conn.commit()
        conn.close()

        return redirect("/")

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = cursor.fetchall()
    conn.close()

    return render_template("index.html", notes=notes)


@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)